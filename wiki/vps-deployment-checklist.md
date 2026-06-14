# VPS Deployment Checklist

## Before deployment
- [ ] Pick the VPS OS, preferably Windows for GUI browser automation.
- [ ] Install Chrome.
- [ ] Install Hermes Agent.
- [ ] Install Python and required packages.
- [ ] Prepare Google Sheets auth.
- [ ] Create the account config file.
- [ ] Decide the Chrome profile naming convention.

## First-time setup on each VPS
1. Open Chrome.
2. Create or choose the dedicated profile for that account.
3. Log in to Sellerboard and Seller Central.
4. Confirm 2FA / verification is complete.
5. Test a manual export/download.
6. Verify the Google Sheets destination tabs.
7. Run the automation once end-to-end.

## Ongoing ops
- [ ] Keep a changelog.
- [ ] Record failures in log.md.
- [ ] Update workflow pages when selectors or export flows change.
- [ ] Keep configs separate per account.
- [ ] Do not reuse one VPS session for multiple accounts unless intentionally designed.

## Acceptance test
The deployment is ready when the VPS can:
- open the correct profile
- download a report
- save it locally
- upload it to the intended sheet
- verify the first few cells
