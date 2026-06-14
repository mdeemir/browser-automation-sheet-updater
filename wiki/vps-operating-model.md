# VPS Operating Model

## Summary
Each account runs on its own VPS with its own browser session and account config.

## Operational flow
1. Read the account config.
2. Open the correct Chrome profile on the VPS.
3. Load Sellerboard or Seller Central.
4. Export the report.
5. Download to the VPS disk.
6. Convert the file if needed.
7. Upload to Google Sheets.
8. Verify the first rows.
9. Write the result to log.md.

## Failure handling
- If a site logs out, stop and re-authenticate on that VPS.
- If the export format changes, update the workflow page.
- If the sheet mapping changes, update the config first, then the workflow docs.

## Scaling rule
If an account needs different credentials or a different browser session, give it a separate VPS rather than sharing one.
