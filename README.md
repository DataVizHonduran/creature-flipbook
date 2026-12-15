# PLW Pokémon Flipbook

Static page: enter a PLW, a hand-drawn flipbook plays instantly. No storage, no backend.

- 1 PLW = 1 page, 12 pages/sec.
- This week's Pokémon = one Gen-1 evolution line (#1–151), picked from the ISO week.
- Every 150 pages draws one form (pencil → watercolor → ink → artwork); 300 pages evolves once, 450 twice (15-page evolution flash between forms).
- Pages left after the final form = celebration (rays + sparkles, denser as PLW grows toward 1000).
- Artwork via PokeAPI sprites repo; procedural original creature if it can't load.

Files: `index.html` (page), `flipbook.js` (renderer).

Pokémon artwork © Nintendo / Game Freak / The Pokémon Company; fan project, not affiliated.
