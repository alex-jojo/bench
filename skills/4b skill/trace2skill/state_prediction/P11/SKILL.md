---
name: p11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

Each glyph toggles the clicked cell's value (0→1 or 1→0) based on its original state. Glyph-specific neighbor effects:
- g1: Toggles the clicked cell and the cell directly below if the cell is 0; leaves them unchanged if the cell is 1.
- g2: Toggles the clicked cell and adjacent cells (left/right/up/down) if the cell is 0; leaves them unchanged if the cell is 1.
- g3: Toggles the clicked cell and all adjacent cells (including diagonals) if the cell is 0; leaves them unchanged if the cell is 1.

Always clip at board edges; transitions only affect cells within bounds. Apply all changes simultaneously using the original board state.

Validate:
- g2 on C (value 1) turns to 0 and affects neighbors
- g2 on E (value 0) turns to 1 and affects neighbors differently
- g3 on corner A (value 0) toggles A, B, D, and diagonals (if within bounds)
- g1 on edge B (value 1) leaves B and its adjacent cells unchanged
