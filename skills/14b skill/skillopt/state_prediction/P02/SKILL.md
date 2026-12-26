

## Glyph Transition Rules

### g1
- **Clicked Update**: Flip cell value (0↔1) regardless of current value.
- **Neighbor Effects**:
  - When clicked value is 1: Update the **down** neighbor (row+1, same column) using this table:
    - (clicked=1, neighbor=0) → 1
    - (clicked=1, neighbor=1) → 1
    - (clicked=0, neighbor=0) → 0
    - (clicked=0, neighbor=1) → 1
  - *Note: H01 step3 shows down neighbor not flipped when out of bounds*

### g2
- **Clicked Update**: Flip cell value (0↔1) regardless of current value.
- **Stencil**: Self-only (no neighbor effects).

### g3
- **Clicked Update**: Flip cell value (0↔1) regardless of current value.
- **Neighbor Effects**:
  - When clicked value is 0: Flip the **up** neighbor (row-1, same column) if it exists:
    - (clicked=0, neighbor=0) → 0
    - (clicked=0, neighbor=1) → 0
  - When clicked value is 1: Flip the **right** neighbor (same row, column+1) if it exists:
    - (clicked=1, neighbor=0) → 0
    - (clicked=1, neighbor=1) → 0
  - *Exception: H01 step3 shows g3 did not flip on 0 due to boundary condition*
