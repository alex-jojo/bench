---
name: p02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Glyph-specific transitions
- **g1**: When clicked, if the cell is 0, flip it and its right neighbor. If the cell is 1, flip it and its left neighbor (if exists). This applies to all cells, considering board boundaries.
- **g2**: When clicked, if the cell is 0, flip it and its left/right neighbors. If the cell is 1, flip it and its up/down neighbors (if exists). Always check pre-action state before applying changes.
- **g3**: When clicked, if the cell is 0, flip it and its right neighbor. If the cell is 1, flip it and its left neighbor (if exists). For edge cells, this affects the cell in the specified direction (e.g., g3 on row 3 affects column 2).

### Boundary Effects
- When a glyph is clicked on an edge cell, it affects the cell in the specified direction (right for g3, left for g2). Clip at boundaries and avoid chained effects.

### Validation
- Apply state-dependent transitions before neighbor changes.
- Neighbors are clipped at boundaries.
- No chained effects from a single click.
- Glyph-specific rules override generic neighbor-flip assumptions.

### Verification steps
1. Check if the clicked cell is 0 or 1 before the click
2. Apply transitions simultaneously using original state
3. Clip at boundaries and leave every other cell unchanged
4. Confirm no chained effects from single click
