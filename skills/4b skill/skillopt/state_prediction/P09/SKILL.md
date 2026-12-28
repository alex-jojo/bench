

If button is clicked with glyph g3: Flip clicked cell value. For each neighbor, if (clicked_value, neighbor_value) = (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 0.

If button is clicked with glyph g2: Flip clicked cell value. For each neighbor, if (clicked_value, neighbor_value) = (0,0) → 1, (0,1) → 1, (1,0) → 0, (1,1) → 1.

If button is clicked with glyph g1: Flip clicked cell value. For each neighbor, if (clicked_value, neighbor_value) = (0,0) → 0, (0,1) → 1, (1,0) → 0, (1,1) → 1.

For all glyphs:
- Apply changes simultaneously using original board state
- Clip at boundaries, keep every other cell unchanged
