from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import sys
import time
import webbrowser
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable, List, Sequence

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from openpyxl import load_workbook


APP_DIR = Path(__file__).resolve().parent
PROJECT_DIR = APP_DIR.parent
DEFAULT_CONFIG_PATH = APP_DIR / "config.json"
GOOGLE_TOKEN_PATH = Path(r"C:\HermesConfig\google_token.json")

SPREADSHEET_ID = "15mvmw94macivuqVmCyMSnNHvM1krlQlxNO_r5kgBidg"

SELLERBOARD_TARGETS = [
    {
        "name": "inventory",
        "sheet_name": "IMPDATA SELLERBOARD",
        "patterns": [r"Zytara_Store_Inventory_*.csv"],
        "source_dirs": [Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Downloads"],
        "pick": "latest",
    },
    {
        "name": "table",
        "sheet_name": "IMPDATA365",
        "patterns": [r"Zytara_Store_DashboardTotals_*.csv"],
        "source_dirs": [Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Downloads"],
        "pick": "latest",
    },
    {
        "name": "trends",
        "sheet_name": "IMP30 days by day",
        "patterns": [r"Zytara_Store_Dashboard_Trends_Units_*.xlsx", r"Zytara_Store_Dashboard_Trends_Units_*.csv"],
        "source_dirs": [Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Downloads"],
        "pick": "latest",
    },
]

SELLER_CENTRAL_TARGETS = [
    {
        "name": "seller_central_primary",
        "sheet_name": "IMPManage FBA",
        "patterns": [r"722*.csv"],
        "source_dirs": [Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Desktop" / "EKLENTİLER" / "yunus eklentiler" / "güncel"],
        "pick": "largest",
    },
    {
        "name": "seller_central_secondary",
        "sheet_name": "IMPReserved ",
        "patterns": [r"722*.csv"],
        "source_dirs": [Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Desktop" / "EKLENTİLER" / "yunus eklentiler" / "güncel"],
        "pick": "smallest",
    },
]


@dataclass
class RunResult:
    name: str
    status: str
    message: str
    rows: int = 0
    path: str = ""


def log(msg: str) -> None:
    now = datetime.now().strftime("%H:%M:%S")
    print(f"[{now}] {msg}", flush=True)


def load_config() -> dict:
    path = DEFAULT_CONFIG_PATH if DEFAULT_CONFIG_PATH.exists() else APP_DIR / "config.example.json"
    if path.exists():
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    return {"accounts": []}


def load_google_creds() -> Credentials:
    if not GOOGLE_TOKEN_PATH.exists():
        raise FileNotFoundError(f"Google token not found: {GOOGLE_TOKEN_PATH}")
    creds = Credentials.from_authorized_user_file(str(GOOGLE_TOKEN_PATH))
    if not creds.valid and creds.refresh_token:
        creds.refresh(Request())
        GOOGLE_TOKEN_PATH.write_text(creds.to_json(), encoding="utf-8")
    return creds


def build_sheets_service():
    creds = load_google_creds()
    return build("sheets", "v4", credentials=creds, cache_discovery=False)


def sniff_csv_rows(path: Path) -> List[List[str]]:
    encodings = ["utf-8-sig", "cp1252", "latin-1"]
    last_error = None
    for encoding in encodings:
        try:
            with path.open("r", encoding=encoding, newline="") as f:
                sample = f.read(8192)
                f.seek(0)
                delimiter = ","
                try:
                    dialect = csv.Sniffer().sniff(sample, delimiters=[",", ";", "\t", "|"])
                    delimiter = dialect.delimiter
                except csv.Error:
                    pass
                reader = csv.reader(f, delimiter=delimiter)
                return [row for row in reader]
        except UnicodeDecodeError as exc:
            last_error = exc
            continue
    raise last_error or UnicodeDecodeError("utf-8", b"", 0, 1, "unable to decode csv")


def rows_from_xlsx(path: Path) -> List[List[str]]:
    wb = load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    rows: List[List[str]] = []
    for values in ws.iter_rows(values_only=True):
        row = ["" if v is None else str(v) for v in values]
        rows.append(row)
    return rows


def normalize_rows(rows: Sequence[Sequence[str]]) -> List[List[str]]:
    out: List[List[str]] = []
    width = max((len(r) for r in rows), default=0)
    for row in rows:
        out.append(["" if cell is None else str(cell) for cell in row] + [""] * (width - len(row)))
    return out


def find_candidate_files(source_dirs: Iterable[Path], patterns: Sequence[str]) -> List[Path]:
    matches: List[Path] = []
    for directory in source_dirs:
        if not directory.exists():
            continue
        for pattern in patterns:
            matches.extend(Path(p) for p in glob.glob(str(directory / pattern)))
    unique = []
    seen = set()
    for p in matches:
        key = str(p).lower()
        if key not in seen and p.exists():
            seen.add(key)
            unique.append(p)
    return unique


def pick_file(files: Sequence[Path], mode: str) -> Path | None:
    if not files:
        return None
    if mode == "largest":
        return max(files, key=lambda p: p.stat().st_size)
    if mode == "smallest":
        return min(files, key=lambda p: p.stat().st_size)
    return max(files, key=lambda p: p.stat().st_mtime)


def upload_rows(service, spreadsheet_id: str, sheet_name: str, rows: Sequence[Sequence[str]]) -> None:
    if not rows:
        raise ValueError(f"No rows to upload for {sheet_name}")
    body = {"values": normalize_rows(rows)}
    service.spreadsheets().values().clear(spreadsheetId=spreadsheet_id, range=f"'{sheet_name}'").execute()
    service.spreadsheets().values().update(
        spreadsheetId=spreadsheet_id,
        range=f"'{sheet_name}'!A1",
        valueInputOption="RAW",
        body=body,
    ).execute()


def verify_sample(service, spreadsheet_id: str, sheet_name: str, rows_to_check: int = 3, cols_to_check: int = 4) -> List[List[str]]:
    resp = service.spreadsheets().values().get(
        spreadsheetId=spreadsheet_id,
        range=f"'{sheet_name}'!A1:{chr(64 + cols_to_check)}{rows_to_check}",
    ).execute()
    return resp.get("values", [])


def open_missing_sources() -> None:
    urls = [
        "https://app.sellerboard.com/en/inventory",
        "https://app.sellerboard.com/en/dashboard?viewType=table&market%5B%5D=Amazon.ca&tablePeriod%5Bstart%5D=1672531200&tablePeriod%5Bend%5D=1705017599&tablePeriod%5Bforecast%5D=false&tableSorting%5Bfield%5D=units&tableSorting%5Bdirection%5D=desc",
        "https://app.sellerboard.com/en/dashboard/?viewType=trends&market%5B%5D=Amazon.ca&trendsParameter=units&trendsSorting%5BperiodStart%5D=1672617600&trendsSorting%5BperiodEnd%5D=1673222399&trendsSorting%5Bfield%5D=value&trendsSorting%5Bdirection%5D=desc&periodsChartRange=Last_30_days_by_day",
    ]
    for url in urls:
        webbrowser.open_new_tab(url)
        time.sleep(0.3)


def process_target(service, target: dict) -> RunResult:
    candidates = find_candidate_files(target["source_dirs"], target["patterns"])
    chosen = pick_file(candidates, target["pick"])
    if chosen is None:
        return RunResult(name=target["name"], status="missing", message=f"No source file found for {target['sheet_name']}")

    try:
        if chosen.suffix.lower() == ".csv":
            rows = sniff_csv_rows(chosen)
        elif chosen.suffix.lower() in {".xlsx", ".xlsm"}:
            rows = rows_from_xlsx(chosen)
        else:
            return RunResult(name=target["name"], status="skipped", message=f"Unsupported file type: {chosen.name}", path=str(chosen))

        upload_rows(service, SPREADSHEET_ID, target["sheet_name"], rows)
        sample = verify_sample(service, SPREADSHEET_ID, target["sheet_name"])
        return RunResult(
            name=target["name"],
            status="ok",
            message=f"Uploaded {len(rows)} rows to {target['sheet_name']} and verified sample {sample[:2]}",
            rows=len(rows),
            path=str(chosen),
        )
    except HttpError as e:
        return RunResult(name=target["name"], status="error", message=f"Google Sheets error: {e}", path=str(chosen))
    except Exception as e:
        return RunResult(name=target["name"], status="error", message=str(e), path=str(chosen))


def maybe_send_telegram(message: str) -> str:
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not token or not chat_id:
        return "telegram-not-configured"
    import urllib.parse
    import urllib.request

    payload = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode("utf-8")
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=payload)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return f"telegram-sent:{resp.status}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Direct-run browser/report workflow")
    parser.add_argument("--open-browser", action="store_true", help="Open Sellerboard pages if files are missing")
    parser.add_argument("--telegram", action="store_true", help="Send Telegram notification if env vars are configured")
    parser.add_argument("--skip-sellercentral", action="store_true", help="Skip Seller Central uploads")
    args = parser.parse_args()

    start = time.time()
    log("Loading config and Google credentials...")
    _ = load_config()
    service = build_sheets_service()
    log("Google Sheets auth ready.")

    results: List[RunResult] = []

    for target in SELLERBOARD_TARGETS:
        log(f"Processing {target['name']} -> {target['sheet_name']}...")
        result = process_target(service, target)
        results.append(result)
        log(f"{result.status.upper()}: {result.message}")

    if not args.skip_sellercentral:
        for target in SELLER_CENTRAL_TARGETS:
            log(f"Processing {target['name']} -> {target['sheet_name']}...")
            result = process_target(service, target)
            results.append(result)
            log(f"{result.status.upper()}: {result.message}")

    if args.open_browser and any(r.status == "missing" for r in results):
        log("Opening browser tabs for any missing source pages...")
        open_missing_sources()

    failed = [r for r in results if r.status in {"error", "missing"}]
    elapsed = time.time() - start

    if failed:
        log(f"Completed with blockers in {elapsed:.1f}s")
        for item in failed:
            log(f"BLOCKER: {item.name}: {item.message}")
        return 2

    log(f"Completed successfully in {elapsed:.1f}s")
    if args.telegram:
        status = maybe_send_telegram("Zytara selllercentral ve sellerboard raporları güncellendi.")
        log(status)
    else:
        log("Telegram disabled; no notification sent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
