---
name: p05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### State and Position-Dependent Rules

- **g1**: Toggles the clicked cell and its right neighbor (if within bounds). If the clicked cell is 0, it becomes 1; if 1, it becomes 0. In edge cases (e.g., rightmost column), only the clicked cell is toggled.
- **g2**: Toggles the clicked cell and its left/right neighbors (if within bounds). State determines direction: 0 → left, 1 → right. In edge cases (e.g., leftmost column), only the clicked cell is toggled.
- **g3**: Toggles the clicked cell and its right neighbor (if within bounds). If the clicked cell is 1, it becomes 0; if 0, it becomes 1. In edge cases (e.g., rightmost column), only the clicked cell is toggled.

### Boundary Handling
- Clip at edges; edge cells affect fewer neighbors (e.g., `G` affects only itself, `I` affects none). Always apply changes simultaneously using the original board state before the action.
- State-dependent effects: Clicking a `0` on `g1` flips to `1` and affects cell below; clicking a `1` on `g2` or `g3` flips to `0` with no neighbor effects.
