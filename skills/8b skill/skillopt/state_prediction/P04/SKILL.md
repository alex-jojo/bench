

## Glyph Transition Rules

### g1
- **Click Effect**: Toggle clicked cell (0 ↔ 1)
- **Neighbor Impact**: Flip **down** neighbor (e.g., G flips F, I flips H)

### g2
- **Click Effect**: Toggle clicked cell (0 ↔ 1)
- **Neighbor Impact**: 
  - If clicked cell was **0**, toggle **right** neighbor
  - If clicked cell was **1**, toggle **left** neighbor

### g3
- **Click Effect**: Toggle clicked cell (0 ↔ 1)
- **Neighbor Impact**: 
  - If clicked cell was **0**, toggle **left** and **up** neighbors
  - If clicked cell was **1**, toggle **right** and **down** neighbors

### Application Rules
- Changes apply **simultaneously** using original board state
- Neighbors are adjacent cells (no wrap-around)
- Clicks do not trigger chained actions
- Neighbor updates follow: 
  - For g2: neighbor_table_00_01 = 00 (0→0, 0→1)
  - For g3: neighbor_table_10_11 = 00 (1→0, 1→1)

## Neighbor Relationships

- **Left neighbor**: For cells in columns 2-3, the cell to the left (e.g., B is left of C)
- **Right neighbor**: For cells in columns 1-2, the cell to the right (e.g., C is right of B)
- **Down neighbor**: For cells in rows 1-2, the cell below (e.g., D is down of A, E is down of B)
- **Up neighbor**: For cells in rows 2-3, the cell above (e.g., E is up of F, H is up of I)

State transitions: Clicking any cell flips its value and the neighbor's value (0→1 or 1→0) based on their original states. No chained clicks or boundary clipping.
