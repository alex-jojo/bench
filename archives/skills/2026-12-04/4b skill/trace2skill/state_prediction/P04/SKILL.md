---
name: p04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### State-dependent glyph rules
- **g1**: Toggle clicked cell if it is 1. If it is 0, toggle the clicked cell and right neighbor (if exists). Edge cells (A, D, G, I) follow special rules.
- **g2**: If the clicked cell is 1, toggle itself and right neighbor. If it is 0, toggle itself and left neighbor (if exists). Clip at boundaries.
- **g3**: If the clicked cell is 1, toggle it and both left/right neighbors (if within bounds). If it is 0, no changes to the clicked cell but adjacent cells may be affected based on glyph rules.

### Boundary effects
Edge cells (e.g., C) may have different behavior. Always verify cell position and neighbors before applying transitions.

### Application guidelines
- Apply all changes simultaneously using the original board state.
- Do not trigger chained clicks.
- Check if the cell is 0 or 1 before applying the transition.
- Verify if the cell is edge or middle position.

DO NOT: Assume g3 affects F when clicked as 1. DO NOT: Assume g1 affects E when clicked as 1 unless explicitly stated.
