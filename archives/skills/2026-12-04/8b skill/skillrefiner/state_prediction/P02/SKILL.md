name: p02-next-state
description: Predict the complete state after one action.

## Transition rules

1. **Glyph-specific rules based on pre-click state (0/1):** 
   - **g1:** If 0 → toggle itself; if 1 → toggle itself and cell below (if exists)
   - **g2:** If 0 → toggle itself; if 1 → toggle itself and cell left (if exists)
   - **g3:** If 0 → toggle itself; if 1 → toggle itself and all right cells in row (clipping at boundaries)

2. **Simultaneous updates:** Apply all changes using the original board state. No chained effects. Keep every other cell unchanged.

3. **Boundary constraints:** Clip at board edges (no cell below/left/right for edge cells). No neighbor toggles for out-of-bounds positions.