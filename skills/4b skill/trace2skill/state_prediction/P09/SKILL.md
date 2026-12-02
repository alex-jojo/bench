---
name: p09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

Check the clicked cell's value (0 or 1) before applying transitions. For each glyph:
- **g1**: If cell is 1, toggle itself and adjacent cells (left, right, up, down). If 0, only toggle itself.
- **g2**: If cell is 1, toggle itself and left/up/down neighbors. If 0, no change.
- **g3**: Toggle itself regardless of neighbors. If 0, becomes 1; if 1, becomes 0.

Neighbors are clipped at board edges: only existing neighbors (within bounds) are affected. Changes are applied simultaneously using the original board state. Adjacency is limited to immediate neighbors (up/down/left/right), not diagonals.

Note: Edge cells (e.g., I) remain unchanged regardless of clicks unless explicitly defined by glyph rules.
