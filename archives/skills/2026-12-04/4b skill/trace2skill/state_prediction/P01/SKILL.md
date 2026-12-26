---
name: p01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific Transition Rules

- **g1**: When clicked on 0, flip self and right cell; when clicked on 1, flip self and left cell.
- **g2**: If the clicked cell is 0, toggle adjacent cells (up/down/left/right) if within bounds. If the cell is 1, flip the cell itself.
- **g3**: If the clicked cell is 0, toggle it and the cell two rows down in the same column (e.g., B→H). If the cell is 1, no change.

### State-dependent Checks
Always check the clicked cell's value (0 or 1) before applying transitions. Rules apply uniformly across all cells with the same glyph.

### Boundary Handling
- Edge cells (e.g., A, G, I) only affect valid neighbors (e.g., A affects A and B; G affects G and H).
- Cells at corners (e.g., A, G, I) follow boundary rules.
- Effects clip at board boundaries; do not affect cells outside the 3x3 grid.

### Strategic Planning
Plan clicks to reach the goal state: For each cell in the goal, determine which glyph to click based on current state and required transition. Apply transitions in order that resolves discrepancies between current and goal states.
