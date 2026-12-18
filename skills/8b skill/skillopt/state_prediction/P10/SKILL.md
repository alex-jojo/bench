

## Glyph Transition Rules

### g1 (Buttons B, D, H)
- **If clicked cell is 0**: Flip to 1; apply neighbor_table_00_01_10_11 for (0, neighbor): 
  - Left neighbor (G) flips 1→0
  - Right neighbor (I) flips 0→1
- **If clicked cell is 1**: Flip to 0; apply neighbor_table_00_01_10_11 for (1, neighbor): 
  - Left neighbor (G) flips 1→0
  - Right neighbor (I) flips 0→1

### g2 (Buttons E, F, G)
- **If clicked cell is 0**: Flip to 1; apply neighbor_table_00_01_10_11 for (0, neighbor): 
  - Left neighbor (D) flips 0→1
  - Right neighbor (F) flips 0→1
  - Down-left neighbor (G) flips 0→1
- **If clicked cell is 1**: Flip to 0; apply neighbor_table_00_01_10_11 for (1, neighbor): 
  - Left neighbor (D) flips 1→0
  - Right neighbor (F) flips 0→1

### g3 (Buttons A, C, I)
- **If clicked cell is 0**: Flip to 1; all neighbors become 1
- **If clicked cell is 1**: Flip to 0; all neighbors become 0

### Neighbor Table Application
- For each neighbor, use original clicked value and original neighbor value to index into neighbor_table_00_01_10_11 in order (clicked, neighbor) = 00, 01, 10, 11. The entry determines the neighbor's final value.
