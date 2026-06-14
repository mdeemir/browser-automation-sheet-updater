# VPS Deployment Pack

## What to copy to each VPS
Minimum viable bundle:
- `app/browser_automation_manager.py`
- `app/config.example.json`
- `app/run_manager.bat`
- `app/bootstrap_vps.py`
- `app/README.md`

Recommended full bundle:
- `app/`
- `wiki/`
- `raw/`
- `index.md`
- `log.md`
- `AGENTS.md`
- `README.md`

## Why the full bundle helps
- The wiki keeps the workflow knowledge close to the worker.
- `index.md` helps the agent find the right note quickly.
- `log.md` records what changed on that VPS.

## One-command flow
After the folder is copied to the VPS:
1. Open the project folder.
2. Run `bootstrap_vps.bat` or `python bootstrap_vps.py`.
3. The bootstrap step creates `config.json` if needed.
4. Open the manager UI.
5. Fill in the account data and save.
6. Log in manually once in Chrome.
7. Run the workflow preview / automation.

## Notes
- The script can prepare the folder and config, but it cannot clone the browser login session.
- Each VPS still needs its own manual Sellerboard / Seller Central sign-in once.
