# Seller Central Report Workflow

## Purpose
Request Amazon reports, wait for them to be generated, download the finished CSV, and load the result into Google Sheets.

## Current observed flow
1. Open the report page.
2. Click `Request .csv Download`.
3. Wait until the status becomes `Download`.
4. Download the newest ready report.
5. Save the file locally.
6. Replace the target sheet tab from A1.
7. Verify the uploaded data.

## Notes
- The key is to wait for the newest report after the request, not an older already-prepared report.
- The flow works best from the existing signed-in desktop Chrome profile.

## Current run evidence
- Source files were already present in `C:/Users/CENGİZ/Desktop/EKLENTİLER/yunus eklentiler/güncel`.
- `722660020617.csv` uploaded to `IMPManage FBA` with 2358 rows.
- `722697020617.csv` uploaded to `IMPReserved ` with 89 rows.
- Verified sample rows after upload in Google Sheets.
