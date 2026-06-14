# Project Overview

This vault stores the operational knowledge for automating browser-based reporting and Google Sheets updates.

## Core loop
1. Open the correct Chrome profile.
2. Navigate to Sellerboard or Seller Central.
3. Export the required report.
4. Save the file locally.
5. Replace the target Google Sheet tab from A1.
6. Verify a few cells after upload.
7. Record the result in `log.md` and update the relevant workflow page.

## Main areas
- [[workflow-sellerboard-to-sheets]]
- [[workflow-seller-central-reports]]
- [[workflow-chrome-profile-automation]]
- [[entity-google-sheets-targets]]
- [[desktop-app-mvp]]
- [[vps-installation-guide]]
- [[vps-deployment-pack]]
- [[vps-first-run-checklist]]

## Notes
- Keep source documents in `raw/`.
- Keep evolving synthesis in `wiki/`.
- If a selector or export flow changes, update the workflow note immediately.
