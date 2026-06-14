# Sellerboard → Google Sheets Workflow

## Purpose
Download Sellerboard exports from the open Chrome profile and replace the matching Google Sheets tab from A1.

## Current observed flow
1. Open the relevant Sellerboard page in the signed-in Chrome profile.
2. Click the export/download control.
3. Choose CSV when available.
4. Wait for the download to finish.
5. Parse the file locally if the export is semicolon-delimited or needs normalization.
6. Upload the rows into Google Sheets, replacing the target tab from A1.
7. Verify the first few cells after upload.

## Known targets
- Inventory → `IMPDATA SELLERBOARD`
- Table period → `IMPDATA365`
- Trends → `IMP30 days by day`

## Notes
- Sellerboard exports may not always arrive as CSV directly.
- Trends may export as `.xlsx`, which can be converted locally before upload.
- The Chrome profile matters; browser automation can fall back to the desktop session if the browser tool lands on a login page.

## Current run evidence
- Inventory export matched `Zytara_Store_Inventory_(2026_06_13_08_54_01_263).csv` and uploaded 3325 rows.
- Table export matched `Zytara_Store_DashboardTotals_01_06_2026-07_06_2026_(2026_06_08_03_10_12_876).csv` and uploaded 8 rows.
- Trends export matched `Zytara_Store_Dashboard_Trends_Units_14_05_2026-13_06_2026_(2026_06_13_09_11_22_110).xlsx` and uploaded 700 rows.
- Verified sample rows after upload in Google Sheets.
