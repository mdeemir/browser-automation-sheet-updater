# Decisions and Conventions

## Decisions
- Use the signed-in desktop Chrome profile for authenticated sites.
- Treat Sellerboard exports as workflow artifacts that may need local normalization.
- Replace sheet contents from A1 instead of appending.
- Keep a log of every completed workflow change.

## Conventions
- `raw/` is immutable source material.
- `wiki/` is the maintained synthesis.
- `index.md` is the map.
- `log.md` is append-only chronology.
- Keep sensitive values redacted.

## Update rule
When a workflow changes, update this note and the relevant workflow page together.
