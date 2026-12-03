name: p07-next-state
description: Predict the complete state after one action.

## Transition rules

- **g1/g2 cells**: Clicking toggles the clicked cell (0↔1) regardless of state; no adjacency effects.
- **g3 cells**: Clicking toggles the clicked cell. If pre-click value is 1, also toggle left/right neighbors (clipped at boundaries). If pre-click value is 0, no neighbor effects.

Apply all changes simultaneously using the original board state. Boundary cells follow clipped adjacency rules (e.g., rightmost cells only affect right neighbor).