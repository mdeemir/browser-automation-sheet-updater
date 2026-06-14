# VPS Sync Checklist

## Use this when cloning the system to a new VPS
1. Copy the project folder.
2. Create a new `config.json` for that VPS.
3. Set the VPS name.
4. Set the Chrome profile name.
5. Set the account-specific URLs.
6. Set the spreadsheet IDs and gids.
7. Confirm the download directory exists.
8. Log in manually once.
9. Save a successful test run in the log.

## Minimal transferable bundle
- `app/browser_automation_manager.py`
- `app/config.example.json`
- `app/config.json`
- `app/run_manager.bat`

## Suggested naming convention
- `vps-1`, `vps-2`, `vps-3`
- `Profile 1`, `Profile 2`, etc.
- `Account 1`, `Account 2`, etc.
