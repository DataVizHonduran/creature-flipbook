# PLW Pokémon Flipbook

Kids submit username + weekly PLW. Each ISO week (America/New_York) picks one Gen-1 evolution line (#1–151, from the week's seed). A kid's book has PLW pages; one Pokémon takes 150 pages to draw (pencil → watercolor → ink → artwork). Every 500 cumulative PLW (all weeks, case-insensitive username) unlocks one evolution: that week, pages after 150 show a 15-page evolution flash, then the next form drawn over 135 pages. Without an unlock, extra pages hold the finished drawing; under 150 pages the drawing stays unfinished. Eevee's branch is picked by the seed. Artwork from PokeAPI; procedural original creature if it can't load.

Pokémon artwork © Nintendo / Game Freak / The Pokémon Company; fan project, not affiliated.

- `index.html`, `flipbook.js` — static site (GitHub Pages, main branch root)
- `apps_script/Code.gs` — form backend, writes a Google Sheet
- `scripts/sync.py` — weekly: Sheet → private `creature-flipbook-data/submissions.csv` + public `data/creatures.json`
- `.github/workflows/weekly.yml` — Mon 06:00 UTC + manual

## Setup
1. New Google Sheet → Extensions → Apps Script → paste `Code.gs`.
2. Project Settings → Script Properties: `FORM_PASSCODE`, `SHEET_TOKEN`.
3. Deploy → New deployment → Web app, execute as Me, access Anyone → copy `/exec` URL.
4. Put URL in `APPS_SCRIPT_URL` in `index.html`.
5. Repo secrets: `SHEET_URL` (the /exec URL), `SHEET_TOKEN`, `DATA_REPO_TOKEN` (fine-grained PAT, contents:write on `creature-flipbook-data`).
