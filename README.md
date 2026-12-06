# PLW Creature Flipbook

Kids submit username + weekly PLW. Each ISO week (America/New_York) gets one procedurally generated original creature; each kid's flipbook of it is PLW pages long (pencil → outline → watercolor → ink).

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
