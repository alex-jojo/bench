---
name: p06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific transition rules

- **g1**: 
  - If cell is 1: Toggle self and right cell (clip at edges)
  - If cell is 0: Flip self, left, right, and up/down neighbors (clip at edges)
- **g2**: 
  - If cell is 1: Set self, left, right, and down neighbors to 0 (clip at edges)
  - If cell is 0: Flip self, left, and up neighbors (clip at edges)
- **g3**: 
  - If cell is 1: Set self to 0
  - If cell is 0: Flip self if it's an edge cell (row 1/3 or column 1/3); otherwise, do not flip

### Boundary Check
- Always verify cell coordinates are within 1-3 rows and 1-3 columns
- For edge cells (row 1/3 or column 1/3), only apply transitions to valid adjacent cells
- For cells in column 1, check left neighbor (if exists)
- For cells in row 1, check down neighbor (if exists)

### Pre-action Verification
- Check the clicked cell's value (0/1) before applying transitions
- Apply all changes simultaneously using the original board state

### State Dependency
Clicking a 0 vs 1 cell with same glyph produces different transitions. Always verify pre-click value.

### Boundary Handling
At edges, clip neighbors but retain rule: e.g., corner g1 toggles cell and two right neighbors (H/I).
