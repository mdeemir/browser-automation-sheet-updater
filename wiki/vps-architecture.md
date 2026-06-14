# VPS Automation Architecture

## Goal
Run the same browser automation workflow on multiple VPS machines so each Seller Central / Sellerboard account has its own isolated environment.

## Recommended topology
- **One VPS per account**
- **One Chrome profile per VPS**
- **One Hermes installation per VPS**
- **One config bundle per VPS**

## Why this works
- Avoids account mixing.
- Keeps browser sessions isolated.
- Makes failures easier to debug.
- Lets the same workflow code be copied to every server.

## Layers
### 1. Shared workflow code
Common automation logic for:
- Sellerboard export download
- Seller Central report download
- Google Sheets replace-from-A1 upload
- verification and logging

### 2. VPS-specific config
Each VPS defines:
- account name
- Chrome profile name/path
- Sellerboard URLs
- Seller Central URLs
- Google Sheets spreadsheet IDs and gids
- local download folders

### 3. Local state on each VPS
- Chrome cookies / login session
- download history
- runtime logs
- temporary files

## Practical rule
Treat the VPS as the worker and the config file as the source of truth for that worker.
