---
name: p07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Universal Toggle Rule
Clicking any cell toggles its own value (0→1 or 1→0) regardless of glyph type. This applies to all glyphs (g1, g2, g3). State-dependent effects override this for specific glyphs.

### Glyph-specific rules
- **g1**: When cell is 0, toggle the cell and its right neighbor (if exists). When 1, toggle the cell and its left neighbor (if exists).
- **g2**: When cell is 0, toggle the cell and its right neighbor (if exists). When 1, toggle the cell, right neighbor, and top neighbor.
- **g3**: When cell is 0, toggle the cell and its left neighbor (if exists). When 1, toggle the cell and its left neighbor.

### Boundary checks
- Clip at board boundaries; edge cells (A, G, I) only affect the clicked cell.
- Edge cells (B, H) affect the clicked cell and one neighbor.
- Center cells (C, E, F) affect the clicked cell and two neighbors.

### Simultaneous application
All changes are calculated using the original board state before the click.

### Validation steps
1. Check the cell's state **before** the click.
2. Apply the glyph's known transition rule.
3. Skip unknown transitions.
4. Confirm neighbor effects are clipped and non-chained.
