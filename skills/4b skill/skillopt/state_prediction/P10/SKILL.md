

### Glyph g1 Transition Rules
- If clicked cell is 0:
  - Cell becomes 1
  - Neighbors A, C, D: apply neighbor_table_00_01_10_11 (0,1,0,1)
- If clicked cell is 1:
  - Cell becomes 0
  - Neighbors A, C, D: apply neighbor_table_10_11_00_01 (1,0,1,0)

### Glyph g2 Transition Rules
- If clicked cell is 0:
  - Cell becomes 1
  - Neighbors D, F: apply neighbor_table_00_01_10_11 (0,1,0,1)
- If clicked cell is 1:
  - Cell becomes 0
  - Neighbors D, F: apply neighbor_table_10_11_00_01 (1,0,1,0)

### Glyph g3 Transition Rules
- If clicked cell is 0:
  - Cell becomes 1
  - Neighbors H (left), I (right): apply neighbor_table_00_01_10_11 (0,1,0,1)
- If clicked cell is 1:
  - Cell becomes 0
  - Neighbors B (left), D (right): apply neighbor_table_10_11_00_01 (1,0,1,0)

Neighbor_table_00_01_10_11:
- g1: 0, 1, 0, 1
- g2: 0, 1, 0, 1
- g3: 0, 1, 1, 0

When a button with glyph g is clicked:
- The clicked cell's value is flipped (0→1 or 1→0).
- For each neighbor, its new value is neighbor_table[g][clicked_value][neighbor_value], where clicked_value is the original value of the clicked cell and neighbor_value is the original value of the neighbor.
