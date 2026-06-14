# Log

## [2026-06-13] bootstrap | wiki created
- Initialized the Obsidian project structure for browser automation knowledge.
- Added schema, index, log, overview, workflow, entity, and source notes.
- Captured the current focus: Sellerboard and Seller Central exports into Google Sheets.

## [2026-06-13] ingest | LLM Wiki pattern
- Added the source idea as a raw note and translated it into a practical wiki-maintenance schema.
- Current operational direction: persist workflows, link related pages, and keep an append-only history of updates.

## [2026-06-13] design | multi-VPS deployment
- Added an initial multi-VPS operating model, deployment checklist, and config template.
- Decision direction: one VPS per account, with isolated Chrome profile and VPS-specific config.

## [2026-06-13] build | desktop app MVP
- Created a Windows Tkinter control panel for managing account configs.
- Added JSON-backed import/export, editable account fields, Google Sheets mappings, and a workflow preview panel.

## [2026-06-13] docs | VPS install guide
- Added a new installation guide and sync checklist for copying the system to other Windows VPS machines.
- Clarified that code is portable but browser sessions must be created per VPS.

## [2026-06-13] docs | VPS deployment pack
- Added a file bundle guide, first-run checklist, and a bootstrap script for preparing new VPS machines.
- Added a one-command bootstrap flow that creates `config.json` from the example when needed.

## [2026-06-14] run | Sellerboard and Seller Central sheet refresh
- Executed the direct workflow runner from `app/run_workflow.py`.
- Uploaded Sellerboard inventory, table, and trends exports, plus Seller Central FBA and reserved inventory files.
- Verified sample rows after upload in Google Sheets and completed successfully.
