# LLM Wiki Pattern

Source idea: build a persistent, compounding wiki from raw sources instead of re-deriving knowledge in chat each time.

## Key ideas
- Raw sources stay immutable.
- The wiki is the maintained synthesis layer.
- An instruction file tells the LLM how to structure, update, and cross-link notes.
- `index.md` provides a content map.
- `log.md` provides a chronological record.
- New answers and discoveries can be filed back into the wiki.

## Why it matters for this project
This project benefits from a maintained wiki because the same browser automation workflows repeat:
- Sellerboard exports
- Seller Central report downloads
- Google Sheets uploads
- Chrome profile behavior on Windows
- recurring failures and fixes

The wiki should capture the stable workflow and the exceptions discovered over time.
