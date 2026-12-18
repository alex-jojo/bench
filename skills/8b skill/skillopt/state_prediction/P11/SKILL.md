

## Glyph Transition Rules

### g1 (buttons: B, F, G)
- **If clicked cell is 0**:
  - Flip clicked cell to 1
  - Apply neighbor_table_00_01_10_11 using (clicked=0, neighbor) values
- **If clicked cell is 1**:
  - Flip clicked cell to 0
  - Apply neighbor_table_00_01_10_11 using (clicked=1, neighbor) values

### g2 (buttons: C, D, E)
- **If clicked cell is 0**:
  - Flip clicked cell to 1
  - Apply neighbor_table_00_01_10_11 using (clicked=0, neighbor) values
- **If clicked cell is 1**:
  - Flip clicked cell to 0
  - Apply neighbor_table_00_01_10_11 using (clicked=1, neighbor) values

### g3 (buttons: A, H, I)
- **If clicked cell is 0**:
  - Flip clicked cell to 1
  - Apply neighbor_table_00_01_10_11 using (clicked=0, neighbor) values
- **If clicked cell is 1**:
  - Flip clicked cell to 0
  - Apply neighbor_table_00_01_10_11 using (clicked=1, neighbor) values

## Update Mechanics
1. Read original board state before click
2. Apply changes simultaneously to all affected cells
3. Clip at boundaries, keep unchanged cells untouched
4. Use neighbor_table_00_01_10_11 for neighbor value calculations

## Neighbor Stencils
- g1/g2/g3 use right neighbor (if exists) as the sole affected neighbor

## Rule: Click Effect
When a cell is clicked:
- **Flipping**: Toggle the clicked cell's value (0→1 or 1→0)
- **Neighbors**: Apply glyph-specific neighbor updates as defined in the transition rules
- **Precondition**: The clicked cell must be identified by its glyph and position
- **Postcondition**: Only the clicked cell's value and specified neighbors change; all others remain the same
