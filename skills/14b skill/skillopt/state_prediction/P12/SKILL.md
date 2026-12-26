

### Glyph Transition Rules

**g2**:
- When clicked=0: Flip self only. No neighbor changes.
- When clicked=1: Flip self (1→0) and set all adjacent neighbors (up, down, left, right) to 0. Neighbor_table_11 = 0 for all neighbors.

**g1**:
- When clicked=0: Flip self only. No neighbor changes.
- When clicked=1: Flip self only. No neighbor changes.

**g3**:
- When clicked=0: Flip self only. No neighbor changes.
- When clicked=1: Flip self only. No neighbor changes.

**Neighbor Table for g2 (clicked=1)**

For any neighbor, regardless of original value:
- (clicked=1, neighbor=0) → 0
- (clicked=1, neighbor=1) → 0

This overrides original neighbor values when g2 is clicked with value 1.

## Note: All updates are applied simultaneously using the original board state. Neighboring cells are determined by their positions in the 3x3 grid (A-I). Neighbor updates follow the neighbor_table_00_01_10_11 format: (clicked, neighbor) → final value.
