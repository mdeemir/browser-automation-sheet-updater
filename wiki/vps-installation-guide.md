# VPS Installation Guide

## Goal
Install the same automation stack on another Windows VPS and keep each account isolated.

## Recommended deployment model
- One VPS per account.
- One Chrome profile per VPS.
- One `config.json` per VPS.
- Same codebase copied to each VPS.

## What to copy to the VPS
Copy this folder structure:
- `app/`
- `wiki/` (optional, for notes and operational memory)
- `raw/` (optional, for source notes)
- `index.md`, `log.md`, `AGENTS.md` (if you want the wiki system there too)

If you only want the app to run, the minimum is:
- `app/browser_automation_manager.py`
- `app/config.json`
- `app/run_manager.bat`

## Prerequisites on the VPS
1. Windows VPS with desktop access.
2. Google Chrome installed.
3. Python installed.
4. Sellerboard and Seller Central accounts available.
5. Google Sheets access already authenticated if you will upload from that VPS.

## Installation steps
1. **Copy the project folder** to the VPS.
2. **Open the app folder**.
3. **Run `run_manager.bat`** to launch the manager.
4. **Create or pick the account record** in the UI.
5. **Set the VPS name** and **Chrome profile**.
6. **Set the download folder** on that VPS.
7. **Paste the Sellerboard / Seller Central URLs** for that account.
8. **Set the Google Sheets spreadsheet IDs and gids**.
9. **Save the account**.
10. **Open Chrome on the VPS and log in** to the correct Sellerboard / Seller Central account.
11. **Test one export manually** to make sure the session works.
12. **Run the workflow** once end-to-end.

## How to transfer the files
Use any of these:
- Git clone from a private repo
- ZIP file copied to the VPS
- RDP shared clipboard / file transfer
- OneDrive / Google Drive / SFTP if you prefer

## First-run checklist
- [ ] Chrome opens with the intended profile
- [ ] Sellerboard login is active
- [ ] Seller Central login is active
- [ ] Download folder exists and is writable
- [ ] Google Sheets target IDs are correct
- [ ] Export downloads correctly
- [ ] Upload path works
- [ ] First rows are verified after upload

## Troubleshooting
### Chrome profile missing
Create a dedicated profile for that VPS and log in once manually.

### Login / 2FA challenge
Pause automation and complete the verification in the browser session.

### Wrong sheet or tab
Update the config first, then rerun the workflow.

### Download path issue
Change the VPS download folder in the config to a local folder that exists on that machine.

## Best practice
Treat each VPS as an independent worker. Do not share one browser session across multiple accounts.
