# Agent Schema for Browser Automation Wiki

## Purpose
This folder is a living knowledge base for the browser automation work that updates Sellerboard / Seller Central data into Google Sheets.

## Folder structure
- `raw/` — immutable source notes, clipped prompts, screenshots, and reference material.
- `wiki/` — maintained synthesis pages written by the LLM.
- `index.md` — content-oriented catalog of wiki pages.
- `log.md` — chronological append-only record of ingests, queries, and workflow changes.

## Maintenance rules
1. Do not rewrite raw sources unless the source itself changes.
2. When new work is completed, update the relevant wiki pages first, then append a short entry to `log.md`.
3. Use wikilinks between related pages.
4. Keep pages small and focused: one concept, workflow, or entity per note when practical.
5. Prefer factual, operational notes over chatty summaries.
6. If a workflow changes, mark the old version as superseded and link to the new one.

## Suggested page types
- Overview / project dashboard
- Workflows
- Entities (sites, sheets, accounts, Chrome profile)
- Troubleshooting / edge cases
- Decisions / conventions
- Source notes

## Style
- Keep headings predictable.
- Use bullet points for operational steps.
- Record concrete paths, sheet names, and selectors when useful.
- Avoid sensitive values; redact tokens, passwords, and personal IDs.

## Current project focus
- Open Chrome profile automation
- Sellerboard exports
- Seller Central report downloads
- Google Sheets replace-from-A1 uploads
- Reliable repeatable daily workflow
- Multi-VPS deployment for one account per server
