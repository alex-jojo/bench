

clicked_cell_flips: If a button is clicked, its value is flipped (0 becomes 1 and 1 becomes 0).

neighbor_table_applies: For each neighbor, if (clicked_value, neighbor_value) is (0,0) → 1, (0,1) → 1, (1,0) → 0, (1,1) → 0.

The stencil for a glyph determines which neighbors are affected. For example, g1 affects right and down neighbors, g3 affects left and down neighbors, and g2 affects left and right neighbors.

If glyph is g3 and clicked cell is 0:
  - Flip to 1
  - No neighbors affected
If glyph is g3 and clicked cell is 1:
  - Flip to 0
  - No neighbors affected
