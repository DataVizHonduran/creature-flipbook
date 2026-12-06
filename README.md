# PLW Pokémon Flipbook

Kids submit username + weekly PLW. Each ISO week (America/New_York) picks one Gen-1 evolution line (#1–151, from the week's seed); kids start at its base form. Every 500 cumulative PLW (summed over all weeks, case-insensitive username) unlocks one evolution stage for that kid's flipbook (e.g. 500 → Charmeleon, 1000 → Charizard). Eevee's branch is picked by the seed. The page loads its official artwork from the PokeAPI sprites repo, extracts the line art, and each kid's flipbook is PLW pages long: pencil traces the lines (0–50%), watercolor (50–75%), ink retrace (75–100%), real artwork resolves on the last pages. If the artwork can't load, a procedural original creature is drawn instead.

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
