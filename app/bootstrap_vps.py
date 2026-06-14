import json
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
CONFIG_PATH = APP_DIR / "config.json"
EXAMPLE_PATH = APP_DIR / "config.example.json"


def ensure_config():
    if CONFIG_PATH.exists():
        print(f"OK: {CONFIG_PATH.name} already exists")
        return
    if EXAMPLE_PATH.exists():
        CONFIG_PATH.write_text(EXAMPLE_PATH.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"CREATED: {CONFIG_PATH.name} from {EXAMPLE_PATH.name}")
        return
    CONFIG_PATH.write_text(json.dumps({"accounts": []}, indent=2), encoding="utf-8")
    print(f"CREATED: {CONFIG_PATH.name} with empty accounts list")


def main():
    print("=== Browser Automation VPS Bootstrap ===")
    print(f"App folder: {APP_DIR}")
    ensure_config()
    print("Next steps:")
    print("1) Open browser_automation_manager.py")
    print("2) Fill in account config")
    print("3) Log into Sellerboard/Seller Central once in the chosen Chrome profile")
    print("4) Run the workflow")


if __name__ == "__main__":
    main()
