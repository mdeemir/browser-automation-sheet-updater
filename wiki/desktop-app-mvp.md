# Desktop App MVP

## Purpose
Provide a small Windows desktop program to manage the variable parts of the automation:
- account name
- VPS name
- Chrome profile
- Sellerboard URLs
- Seller Central URL
- Google Sheets IDs and gids

## Current scope
- JSON-backed config editor
- account list on the left
- editable form on the right
- import/export support
- workflow preview panel

## Next step
Connect the selected account to the actual browser automation runner so the app can:
1. open the correct VPS/browser profile
2. download the report
3. upload the file to the matching Google Sheet
4. log the result

## Notes
This MVP is meant to be a control panel first, automation runner second.
