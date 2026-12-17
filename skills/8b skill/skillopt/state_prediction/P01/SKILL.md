

## Glyph Transition Rules

### g1 (A, H, I)
- If clicked cell is 0:
  - Flip self to 1
  - Apply neighbor_table_00_01_10_11 for (clicked=0, neighbor=original value) to B/D/F (for A), G/I (for H), D/F (for I)
- If clicked cell is 1:
  - Flip self to 0
  - Apply neighbor_table_00_01_10_11 for (clicked=1, neighbor=original value) to B/D/F (for A), G/I (for H), D/F (for I)

### g3 (B, C, D)
- If clicked cell is 0:
  - Flip self to 1
  - Apply neighbor_table_00_01_10_11 for (clicked=0, neighbor=original value) to A/C/E (for B), A/D (for C), B/E/G (for D)
- If clicked cell is 1:
  - Flip self to 0
  - Apply neighbor_table_00_01_10_11 for (clicked=1, neighbor=original value) to A/C/E (for B), A/D (for C), B/E/G (for D)

### g2 (E, F, G)
- If clicked cell is 0:
  - Flip self to 1
  - Apply neighbor_table_00_01_10_11 for (clicked=0, neighbor=original value) to D/F/H (for E), C/E/H (for F), E/H (for G)
- If clicked cell is 1:
  - Flip self to 0
  - Apply neighbor_table_00_01_10_11 for (clicked=1, neighbor=original value) to D/F/H (for E), C/E/H (for F), E/H (for G)

## State Update Constraints

- Apply all changes simultaneously using original board state
- Clip boundary interactions (no out-of-bounds effects)
- No chained clicks (single action per step)
- Neighbor updates use (clicked, neighbor) = 00, 01, 10, 11 lookup table
- Terminal reward is 1 if colors match goal and clicks are exhausted
