# Browser Automation Manager

This is a small Windows desktop app for managing multiple account profiles and sheet mappings for browser-based Sellerboard / Seller Central workflows.

## What it does now
- Stores multiple account configs in JSON
- Lets you edit Chrome profile, VPS name, URLs, and Google Sheets IDs/gids
- Exports / imports config files
- Shows a workflow preview for the selected account

## What it will connect to next
- Chrome-based login session on each VPS
- Sellerboard export/download automation
- Seller Central report download automation
- Google Sheets upload / replace pipeline

## Run the manager
```bash
python browser_automation_manager.py
```

## Run the direct workflow
```bash
python run_workflow.py
```

Optional flags:
- `--open-browser` opens the Sellerboard pages if a source file is missing.
- `--telegram` sends the success message if `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` are set.
- `--skip-sellercentral` skips the Seller Central upload part.

## Windows launcher
- `run_workflow.bat` starts the direct runner from Explorer.

## Config files
- `config.example.json` — starter template
- `config.json` — your live local config

## Notes
- Windows GUI automation is the target environment.
- Use one VPS per account to keep sessions isolated.
