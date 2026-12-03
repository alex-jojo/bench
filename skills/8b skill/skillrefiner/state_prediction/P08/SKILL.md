name: p08-next-state
description: Predict the complete state after one action.

## Transition rules

For each clicked cell, apply these rules using the pre-click state:

- **g1**: If cell is 0 → toggle self and cell below; if 1 → toggle self and cell above
- **g2**: Toggle self regardless of state
- **g3**: If cell is 0 → toggle self and right neighbor; if 1 → toggle self and left neighbor

All changes are applied simultaneously using the original board state. Clip at boundaries and keep every other cell unchanged. Neighbor interactions are context-sensitive and depend on both glyph type and pre-click state.

