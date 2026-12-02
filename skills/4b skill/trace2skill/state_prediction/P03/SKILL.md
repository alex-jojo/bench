---
name: p03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific rules
- **g1**: Toggles clicked cell and adjacent right (if exists) when pre-click value is 0. When pre-click value is 1, toggles clicked cell and down (if exists) in row 1 (B) or right (if exists) in row 3 (H).
- **g2**: Toggles clicked cell and orthogonal neighbors (up/down/left/right) when pre-click value is 1. Neighbors are unaffected when pre-click value is 0. Behavior varies based on cell position (e.g., corner cells affect fewer neighbors).
- **g3**: Toggles clicked cell and right neighbor when pre-click value is 1. No effect on 0 cells. At board boundaries, only affects valid adjacent cells.

### Verification checklist
1. Check pre-click value of clicked cell
2. Apply glyph-specific rule based on value and position
3. Clip transitions at board boundaries for edge cells
4. Apply changes simultaneously to all affected cells

### Boundary conditions
For edge cells, transitions stop at the grid boundary. Only affect cells within board bounds. Do not trigger chained clicks.

### Strategic targeting
Focus on key cells (e.g., E, A, D, H) to align with the goal pattern. Plan clicks systematically to adjust cells in sequence.
