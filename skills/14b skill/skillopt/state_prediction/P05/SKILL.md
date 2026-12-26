

## Glyph Transition Rules

### g1
- Always flip the clicked cell.
- When clicked value is 1: Set down neighbor to 1 (regardless of original value).
- Example: Clicking B (value=1) flips B and sets down neighbor E to 1.

### g2
- Always flip the clicked cell.
- No neighbors affected.
- Example: Clicking G (value=1) flips G only.

### g3
- Always flip the clicked cell.
- Apply neighbor_table_00_01_10_11 = [1,1,0,0] to right neighbor:
  - (clicked=0, neighbor=0) → 1
  - (clicked=0, neighbor=1) → 1
  - (clicked=1, neighbor=0) → 0
  - (clicked=1, neighbor=1) → 0
- Example: Clicking E (value=0) flips E and sets right neighbor F to 1 if original value was 1.

**General Constraints**
- Updates apply to original board state simultaneously
- Neighbors clipped at boundaries, no chained clicks
- Terminal reward 1 only if final state matches goal
