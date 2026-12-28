

If a cell is clicked:
- Flip its value (0→1, 1→0)
- For each neighbor, apply neighbor_table_00_01_10_11 using original board state
- All changes apply simultaneously

Glyph 'g1' has stencil 'self' (no neighbors), 'g2' has stencil 'down_right' (lower and right neighbors), 'g3' has stencil 'up_left' (upper and left neighbors).

Neighbor_table_00_01_10_11: 00→0, 01→1, 10→1, 11→0 (neighbor value is flipped if clicked value is 1).

If glyph is g3 and clicked is 0, neighbor 0 becomes 0 (rule_g3_00_0)
If glyph is g3 and clicked is 0, neighbor 1 becomes 0 (rule_g3_01_0)
