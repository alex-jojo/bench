name: p03-next-state
description: Predict the complete state after one action.

## Transition rules

1. **Self-toggle base rule**: Clicking a cell always flips its own value (0↔1) exclusively, with no neighbor effects. Glyph type and pre-click state determine the toggle outcome but not neighbor interactions.
2. **Glyph-specific exceptions**: 
   - g2 cells: When clicked, toggle self (0↔1) and additionally flip adjacent cells (including diagonals) if pre-click state was 0.
   - g1/g3 cells: Only toggle self (0↔1) regardless of pre-click state.
3. **Boundary handling**: Clip at board edges; cells beyond grid boundaries have no effect.

Apply all changes simultaneously using the original board state. Do not trigger chained clicks.