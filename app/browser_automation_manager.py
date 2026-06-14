import json
import os
import subprocess
import sys
import tkinter as tk
from dataclasses import dataclass, asdict
from pathlib import Path
from tkinter import filedialog, messagebox, ttk


APP_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG_PATH = APP_DIR / "config.json"
EXAMPLE_CONFIG_PATH = APP_DIR / "config.example.json"


@dataclass
class SheetTarget:
    spreadsheet_id: str = ""
    gid: str = ""


@dataclass
class AccountConfig:
    name: str = ""
    vps_name: str = ""
    chrome_profile: str = ""
    download_dir: str = ""
    sellerboard_inventory_url: str = "https://app.sellerboard.com/en/inventory"
    sellerboard_table_url: str = ""
    sellerboard_trends_url: str = ""
    seller_central_url: str = ""
    inventory_sheet: SheetTarget = SheetTarget()
    table_sheet: SheetTarget = SheetTarget()
    trends_sheet: SheetTarget = SheetTarget()


DEFAULT_TEMPLATE = {
    "accounts": [
        {
            "name": "Account 1",
            "vps_name": "vps-1",
            "chrome_profile": "Profile 3",
            "download_dir": str(Path.home() / "Downloads"),
            "sellerboard_inventory_url": "https://app.sellerboard.com/en/inventory",
            "sellerboard_table_url": "https://app.sellerboard.com/en/dashboard?viewType=table&market%5B%5D=Amazon.ca&tablePeriod%5Bstart%5D=1672531200&tablePeriod%5Bend%5D=1705017599&tablePeriod%5Bforecast%5D=false&tableSorting%5Bfield%5D=units&tableSorting%5Bdirection%5D=desc",
            "sellerboard_trends_url": "https://app.sellerboard.com/en/dashboard/?viewType=trends&market%5B%5D=Amazon.ca&trendsParameter=units&trendsSorting%5BperiodStart%5D=1672617600&trendsSorting%5BperiodEnd%5D=1673222399&trendsSorting%5Bfield%5D=value&trendsSorting%5Bdirection%5D=desc&periodsChartRange=Last_30_days_by_day",
            "seller_central_url": "",
            "inventory_sheet": {"spreadsheet_id": "", "gid": "1016002027"},
            "table_sheet": {"spreadsheet_id": "", "gid": "2031709098"},
            "trends_sheet": {"spreadsheet_id": "", "gid": "1946491004"},
        }
    ]
}


class ConfigStore:
    def __init__(self, path: Path):
        self.path = path
        self.data = {"accounts": []}

    def load(self):
        source = self.path if self.path.exists() else EXAMPLE_CONFIG_PATH
        if source.exists():
            with source.open("r", encoding="utf-8") as f:
                self.data = json.load(f)
        else:
            self.data = {"accounts": []}
        return self.data

    def save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)


class AccountEditor(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.store = ConfigStore(DEFAULT_CONFIG_PATH)
        self.accounts = []
        self.current_index = None
        self._build_ui()
        self._load_accounts()

    def _build_ui(self):
        self.master.title("Browser Automation Manager")
        self.master.geometry("1320x820")

        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        left = ttk.Frame(self, padding=12)
        left.grid(row=0, column=0, sticky="nsw")
        left.rowconfigure(2, weight=1)

        right = ttk.Frame(self, padding=12)
        right.grid(row=0, column=1, sticky="nsew")
        for i in range(4):
            right.columnconfigure(i, weight=1)

        ttk.Label(left, text="Accounts", font=("Segoe UI", 12, "bold")).grid(row=0, column=0, sticky="w")
        btn_row = ttk.Frame(left)
        btn_row.grid(row=1, column=0, sticky="ew", pady=(8, 10))
        ttk.Button(btn_row, text="New", command=self.new_account).pack(side="left", padx=(0, 6))
        ttk.Button(btn_row, text="Duplicate", command=self.duplicate_account).pack(side="left", padx=(0, 6))
        ttk.Button(btn_row, text="Delete", command=self.delete_account).pack(side="left", padx=(0, 6))
        ttk.Button(btn_row, text="Import", command=self.import_config).pack(side="left", padx=(0, 6))
        ttk.Button(btn_row, text="Export", command=self.export_config).pack(side="left")

        self.tree = ttk.Treeview(left, columns=("vps", "profile"), show="headings", height=24)
        self.tree.heading("vps", text="VPS")
        self.tree.heading("profile", text="Chrome Profile")
        self.tree.column("vps", width=120, anchor="w")
        self.tree.column("profile", width=180, anchor="w")
        self.tree.grid(row=2, column=0, sticky="nsw")
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        scroll = ttk.Scrollbar(left, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        scroll.grid(row=2, column=1, sticky="ns")

        # Right side form fields
        self.vars = {
            "name": tk.StringVar(),
            "vps_name": tk.StringVar(),
            "chrome_profile": tk.StringVar(),
            "download_dir": tk.StringVar(),
            "sellerboard_inventory_url": tk.StringVar(),
            "sellerboard_table_url": tk.StringVar(),
            "sellerboard_trends_url": tk.StringVar(),
            "seller_central_url": tk.StringVar(),
            "inventory_spreadsheet_id": tk.StringVar(),
            "inventory_gid": tk.StringVar(),
            "table_spreadsheet_id": tk.StringVar(),
            "table_gid": tk.StringVar(),
            "trends_spreadsheet_id": tk.StringVar(),
            "trends_gid": tk.StringVar(),
        }

        ttk.Label(right, text="Account details", font=("Segoe UI", 13, "bold")).grid(row=0, column=0, columnspan=4, sticky="w")

        self._add_labeled_entry(right, "Name", "name", 1, 0, 2)
        self._add_labeled_entry(right, "VPS name", "vps_name", 1, 2, 2)
        self._add_labeled_entry(right, "Chrome profile", "chrome_profile", 2, 0, 2)
        self._add_labeled_entry(right, "Download dir", "download_dir", 2, 2, 2, browse=True)
        self._add_labeled_entry(right, "Sellerboard inventory URL", "sellerboard_inventory_url", 3, 0, 4)
        self._add_labeled_entry(right, "Sellerboard table URL", "sellerboard_table_url", 4, 0, 4)
        self._add_labeled_entry(right, "Sellerboard trends URL", "sellerboard_trends_url", 5, 0, 4)
        self._add_labeled_entry(right, "Seller Central URL", "seller_central_url", 6, 0, 4)

        sheet_frame = ttk.LabelFrame(right, text="Google Sheets targets", padding=10)
        sheet_frame.grid(row=7, column=0, columnspan=4, sticky="nsew", pady=(14, 10))
        for i in range(4):
            sheet_frame.columnconfigure(i, weight=1)

        self._add_sheet_row(sheet_frame, "Inventory", "inventory_spreadsheet_id", "inventory_gid", 0)
        self._add_sheet_row(sheet_frame, "Table", "table_spreadsheet_id", "table_gid", 1)
        self._add_sheet_row(sheet_frame, "Trends", "trends_spreadsheet_id", "trends_gid", 2)

        actions = ttk.Frame(right)
        actions.grid(row=8, column=0, columnspan=4, sticky="ew", pady=(6, 10))
        ttk.Button(actions, text="Save account", command=self.save_current).pack(side="left", padx=(0, 6))
        ttk.Button(actions, text="Preview workflow", command=self.run_selected_workflow).pack(side="left", padx=(0, 6))
        ttk.Button(actions, text="Run now", command=self.run_direct_workflow).pack(side="left", padx=(0, 6))
        ttk.Button(actions, text="Open config folder", command=self.open_config_folder).pack(side="left", padx=(0, 6))
        ttk.Button(actions, text="Reload", command=self._load_accounts).pack(side="left")

        log_frame = ttk.LabelFrame(right, text="Run preview / log", padding=10)
        log_frame.grid(row=9, column=0, columnspan=4, sticky="nsew")
        right.rowconfigure(9, weight=1)
        self.log = tk.Text(log_frame, height=12, wrap="word")
        self.log.pack(fill="both", expand=True)

        self.pack(fill="both", expand=True)

    def _add_labeled_entry(self, parent, label, key, row, col, colspan, browse=False):
        ttk.Label(parent, text=label).grid(row=row, column=col, sticky="w", padx=(0, 8), pady=5)
        entry = ttk.Entry(parent, textvariable=self.vars[key])
        entry.grid(row=row, column=col + 1, columnspan=colspan - 1 if colspan > 1 else 1, sticky="ew", pady=5)
        parent.columnconfigure(col + 1, weight=1)
        if browse:
            ttk.Button(parent, text="Browse", command=self.browse_download_dir).grid(row=row, column=col + colspan, sticky="w", padx=(8, 0))

    def _add_sheet_row(self, parent, label, id_key, gid_key, row):
        ttk.Label(parent, text=label).grid(row=row, column=0, sticky="w", pady=4)
        ttk.Entry(parent, textvariable=self.vars[id_key]).grid(row=row, column=1, sticky="ew", padx=(8, 8), pady=4)
        ttk.Entry(parent, textvariable=self.vars[gid_key], width=14).grid(row=row, column=2, sticky="ew", padx=(0, 8), pady=4)
        ttk.Label(parent, text="Spreadsheet ID").grid(row=row, column=3, sticky="w")

    def _load_accounts(self):
        data = self.store.load()
        self.accounts = data.get("accounts", [])
        self.refresh_tree()
        if self.accounts:
            self.tree.selection_set(self.tree.get_children()[0])
            self.tree.focus(self.tree.get_children()[0])
            self.load_into_form(0)
        else:
            self.clear_form()
        self.write_log(f"Loaded {len(self.accounts)} account(s) from config.")

    def refresh_tree(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, account in enumerate(self.accounts):
            self.tree.insert("", "end", iid=str(idx), values=(account.get("vps_name", ""), account.get("chrome_profile", "")))

    def clear_form(self):
        for var in self.vars.values():
            var.set("")
        self.current_index = None

    def load_into_form(self, index):
        if index is None or index < 0 or index >= len(self.accounts):
            return
        account = self.accounts[index]
        self.current_index = index
        self.vars["name"].set(account.get("name", ""))
        self.vars["vps_name"].set(account.get("vps_name", ""))
        self.vars["chrome_profile"].set(account.get("chrome_profile", ""))
        self.vars["download_dir"].set(account.get("download_dir", ""))
        self.vars["sellerboard_inventory_url"].set(account.get("sellerboard_inventory_url", ""))
        self.vars["sellerboard_table_url"].set(account.get("sellerboard_table_url", ""))
        self.vars["sellerboard_trends_url"].set(account.get("sellerboard_trends_url", ""))
        self.vars["seller_central_url"].set(account.get("seller_central_url", ""))
        self.vars["inventory_spreadsheet_id"].set(account.get("inventory_sheet", {}).get("spreadsheet_id", ""))
        self.vars["inventory_gid"].set(account.get("inventory_sheet", {}).get("gid", ""))
        self.vars["table_spreadsheet_id"].set(account.get("table_sheet", {}).get("spreadsheet_id", ""))
        self.vars["table_gid"].set(account.get("table_sheet", {}).get("gid", ""))
        self.vars["trends_spreadsheet_id"].set(account.get("trends_sheet", {}).get("spreadsheet_id", ""))
        self.vars["trends_gid"].set(account.get("trends_sheet", {}).get("gid", ""))

    def on_select(self, _event=None):
        selected = self.tree.selection()
        if not selected:
            return
        self.load_into_form(int(selected[0]))

    def collect_form(self):
        return {
            "name": self.vars["name"].get().strip(),
            "vps_name": self.vars["vps_name"].get().strip(),
            "chrome_profile": self.vars["chrome_profile"].get().strip(),
            "download_dir": self.vars["download_dir"].get().strip(),
            "sellerboard_inventory_url": self.vars["sellerboard_inventory_url"].get().strip(),
            "sellerboard_table_url": self.vars["sellerboard_table_url"].get().strip(),
            "sellerboard_trends_url": self.vars["sellerboard_trends_url"].get().strip(),
            "seller_central_url": self.vars["seller_central_url"].get().strip(),
            "inventory_sheet": {
                "spreadsheet_id": self.vars["inventory_spreadsheet_id"].get().strip(),
                "gid": self.vars["inventory_gid"].get().strip(),
            },
            "table_sheet": {
                "spreadsheet_id": self.vars["table_spreadsheet_id"].get().strip(),
                "gid": self.vars["table_gid"].get().strip(),
            },
            "trends_sheet": {
                "spreadsheet_id": self.vars["trends_spreadsheet_id"].get().strip(),
                "gid": self.vars["trends_gid"].get().strip(),
            },
        }

    def save_current(self):
        account = self.collect_form()
        if not account["name"]:
            messagebox.showwarning("Missing data", "Account name is required.")
            return
        if self.current_index is None:
            self.accounts.append(account)
            self.current_index = len(self.accounts) - 1
        else:
            self.accounts[self.current_index] = account
        self.store.data = {"accounts": self.accounts}
        self.store.save()
        self.refresh_tree()
        self.tree.selection_set(str(self.current_index))
        self.tree.focus(str(self.current_index))
        self.write_log(f"Saved account: {account['name']}")
        messagebox.showinfo("Saved", f"Saved {account['name']}.")

    def new_account(self):
        self.clear_form()
        self.write_log("Created new blank account form.")

    def duplicate_account(self):
        if self.current_index is None:
            return
        source = self.collect_form()
        source["name"] = f"{source['name']} copy" if source["name"] else "New copy"
        self.accounts.append(source)
        self.store.data = {"accounts": self.accounts}
        self.store.save()
        self.refresh_tree()
        self.tree.selection_set(str(len(self.accounts) - 1))
        self.tree.focus(str(len(self.accounts) - 1))
        self.load_into_form(len(self.accounts) - 1)
        self.write_log(f"Duplicated account to: {source['name']}")

    def delete_account(self):
        if self.current_index is None:
            return
        if not messagebox.askyesno("Delete", "Delete selected account?"):
            return
        deleted = self.accounts.pop(self.current_index)
        self.store.data = {"accounts": self.accounts}
        self.store.save()
        self.refresh_tree()
        if self.accounts:
            self.current_index = min(self.current_index, len(self.accounts) - 1)
            self.tree.selection_set(str(self.current_index))
            self.tree.focus(str(self.current_index))
            self.load_into_form(self.current_index)
        else:
            self.clear_form()
        self.write_log(f"Deleted account: {deleted.get('name', '')}")

    def browse_download_dir(self):
        chosen = filedialog.askdirectory(title="Choose download directory")
        if chosen:
            self.vars["download_dir"].set(chosen)

    def import_config(self):
        path = filedialog.askopenfilename(
            title="Import config",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialdir=str(APP_DIR),
        )
        if not path:
            return
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.store.data = data
        self.store.save()
        self._load_accounts()
        self.write_log(f"Imported config from {path}")

    def export_config(self):
        default_name = f"accounts-export.json"
        path = filedialog.asksaveasfilename(
            title="Export config",
            defaultextension=".json",
            initialfile=default_name,
            filetypes=[("JSON files", "*.json")],
            initialdir=str(APP_DIR),
        )
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"accounts": self.accounts}, f, ensure_ascii=False, indent=2)
        self.write_log(f"Exported config to {path}")
        messagebox.showinfo("Exported", f"Exported to {path}")

    def open_config_folder(self):
        folder = str(APP_DIR)
        if sys.platform.startswith("win"):
            os.startfile(folder)  # type: ignore[attr-defined]
        elif sys.platform == "darwin":
            subprocess.Popen(["open", folder])
        else:
            subprocess.Popen(["xdg-open", folder])

    def run_selected_workflow(self):
        if self.current_index is None:
            messagebox.showwarning("No account", "Select or save an account first.")
            return
        account = self.collect_form()
        lines = [
            f"Plan for {account['name']} ({account['vps_name']})",
            f"Chrome profile: {account['chrome_profile']}",
            f"Download dir: {account['download_dir']}",
            "Sellerboard inventory: " + account["sellerboard_inventory_url"],
            "Sellerboard table: " + account["sellerboard_table_url"],
            "Sellerboard trends: " + account["sellerboard_trends_url"],
            "Seller Central: " + account["seller_central_url"],
            f"Inventory sheet gid: {account['inventory_sheet']['gid']}",
            f"Table sheet gid: {account['table_sheet']['gid']}",
            f"Trends sheet gid: {account['trends_sheet']['gid']}",
            "Next step: wire this account into the browser automation runner.",
        ]
        self.write_log("\n".join(lines))
        messagebox.showinfo("Workflow preview", "Preview written to the log panel.")

    def run_direct_workflow(self):
        script = APP_DIR / "run_workflow.py"
        if not script.exists():
            messagebox.showerror("Missing runner", f"Cannot find {script}")
            return
        cmd = [sys.executable, str(script)]
        self.write_log(f"Starting direct runner: {' '.join(cmd)}")
        subprocess.Popen(cmd, cwd=str(APP_DIR))
        messagebox.showinfo("Runner started", "Direct workflow runner launched in a separate process.")

    def write_log(self, text):
        self.log.insert("end", text + "\n\n")
        self.log.see("end")


def ensure_example_config():
    if not EXAMPLE_CONFIG_PATH.exists():
        EXAMPLE_CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with EXAMPLE_CONFIG_PATH.open("w", encoding="utf-8") as f:
            json.dump(DEFAULT_TEMPLATE, f, ensure_ascii=False, indent=2)


def main():
    ensure_example_config()
    root = tk.Tk()
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    app = AccountEditor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
