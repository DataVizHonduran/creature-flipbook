# PLW Pokémon Flipbook

Static page: enter a PLW, a hand-drawn flipbook plays instantly. No storage, no backend.

- 1 PLW = 1 page, 12 pages/sec. PLW capped at 310 (300 = two forms, +10 pages of celebration).
- Random Gen-1 evolution line (#1–151) on each page load; 🎲 button re-rolls.
- Every 150 pages draws one form (pencil → watercolor → ink → artwork); 300 pages evolves once (15-page evolution flash between forms).
- Pages left after the final form = celebration (rays + sparkles, densest at 300).
- Artwork via PokeAPI sprites repo; procedural original creature if it can't load.

Files: `index.html` (page), `flipbook.js` (renderer).

Pokémon artwork © Nintendo / Game Freak / The Pokémon Company; fan project, not affiliated.
