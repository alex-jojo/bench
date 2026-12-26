

## Glyph Rule Definitions

### g1
- When clicked is 0:
  - clicked_update: flip (0→1)
  - stencil: right
  - neighbor_table_00_01_10_11: [X, 0, X, X] (only (0,1) entry is 0)
- When clicked is 1:
  - clicked_update: flip (1→0)
  - stencil: down_right
  - neighbor_table_00_01_10_11: [X, X, 1, X] (only (1,0) entry is 1)

### g2
- When clicked is 0:
  - clicked_update: flip (0→1)
  - stencil: left_right
  - neighbor_table_00_01_10_11: [1, 1, X, X] (entries for (0,0) and (0,1) are 1)
- When clicked is 1:
  - clicked_update: no flip
  - stencil: down
  - neighbor_table_00_01_10_11: [X, X, 0, X] (entry for (1,0) is 0)

### g3
- When clicked is 0:
  - clicked_update: flip (0→1)
  - stencil: down
  - neighbor_table_00_01_10_11: [X, X, 1, X] (entry for (0,0) is 1)
- When clicked is 1:
  - clicked_update: flip (1→0)
  - stencil: right
  - neighbor_table_00_01_10_11: [X, 0, X, X] (entry for (1,1) is 0)

**General Constraints**
- Updates are applied simultaneously using the original board state.
- Neighbors are clipped at board boundaries.
- Chained clicks are not triggered.
