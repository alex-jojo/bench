

If a cell is clicked, its value is flipped (0 becomes 1, 1 becomes 0).

If glyph is 'g1', then:
- Clicked cell flips (0→1, 1→0)
- Neighbors: (clicked=0, neighbor=0) → 0; (clicked=0, neighbor=1) → 1

If glyph is 'g2', then:
- Clicked cell flips (0→1, 1→0)
- Neighbors: (clicked=0, neighbor=0) → 0; (clicked=0, neighbor=1) → 1; (clicked=1, neighbor=0) → 0; (clicked=1, neighbor=1) → 1

If glyph is 'g3', then:
- Clicked cell flips (0→1, 1→0)
- Neighbors I, H updated using neighbor_table:
  - (0,0) → 0
  - (0,1) → 1
  - (1,0) → 1
  - (1,1) → 0
