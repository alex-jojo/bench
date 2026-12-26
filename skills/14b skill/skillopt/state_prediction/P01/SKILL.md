

## Neighbor Update Rules

For each glyph, when a cell is clicked, the following applies:

### g1
- Regardless of clicked value (0/1), flip self only.
- Example: (clicked=0, neighbor=0) → 1; (clicked=1, neighbor=1) → 0

### g2
- When clicked cell is 0:
  - Flip self.
  - Apply neighbor_table_00_01_10_11 to down and right neighbors:
    - (0,0) → 1
    - (0,1) → 0
- When clicked cell is 1:
  - Flip self.
  - Apply neighbor_table_00_01_10_11 to up and right neighbors:
    - (1,1) → 0
    - (1,0) → 1

### g3
- When clicked cell is 0:
  - Flip self and left neighbor (if exists)
  - Apply neighbor_table_00_01_10_11 to self and left neighbor:
    - (0,0) → 1
    - (0,1) → 1
- When clicked cell is 1:
  - Flip self only
  - Example: (clicked=1, neighbor=0) → 0; (clicked=1, neighbor=1) → 0

## Neighbor Table for g2
- (clicked=0, neighbor=0) → 1
- (clicked=0, neighbor=1) → 0
- (clicked=1, neighbor=1) → 0
- (clicked=1, neighbor=0) → 1

## General Application Rules
- All updates applied simultaneously using original board state.
- Neighbors determined by original values before changes.
- No chained clicks or additional reactions triggered.
