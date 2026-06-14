# Chrome Profile Automation

## Purpose
Use the existing Windows Chrome profile instead of logging in from scratch.

## Relevant facts
- The user’s automation profile is the existing signed-in Chrome session.
- The profile is identified in Chrome User Data as `Profile 3`.
- Browser automation may sometimes be redirected to a login page; in that case, the desktop Chrome session should be used.

## Why this matters
- Sellerboard and Seller Central actions depend on the authenticated session.
- Reusing the open profile reduces repeated login friction and avoids extra verification steps.
