# Design update — readability pass

- Project cards are now landscape 560×300 SVGs displayed two per row instead of three.
- Project titles increased to 48px and descriptions to 18px with up to three wrapped lines.
- Added subtle micro-grid texture, animated status indicators, scan line, orbit ring, accent gradient and hover-like arrow treatment.
- Kept cream/ink/burnt-orange palette and light/dark variants.
- Rebuilt README references with new SVG hashes to avoid stale image cache.

Run `python scripts/render_cards.py` after editing `data/profile.json`.
