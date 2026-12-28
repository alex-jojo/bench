

If a cell is clicked:
- Check its original value (0 or 1)
- Apply glyph-specific transition rules
- For each neighbor:
  - Use neighbor_table[glyph][clicked_value][neighbor_value] to determine new value
  - Apply this value to the neighbor
- Clicked cell flips (0→1, 1→0)

Glyph-specific neighbor_table:
- g1: [[0,0],[1,1]] (00→0, 01→1, 10→0, 11→1)
- g2: [[1,0],[0,1]] (00→1, 01→0, 10→1, 11→0)
- g3: [[0,1],[1,0]] (00→0, 01→1, 10→1, 11→0)

Neighbor stencil rules:
- g1: adjacent cells (left/right/up/down)
- g2: diagonal cells (up-left, up-right, down-left, down-right)
- g3: all adjacent cells (including diagonals)

State transition constraints:
- Changes apply to original state before click
- No chained clicks
- Boundary cells clip at edges
- Every other cell remains unchanged
