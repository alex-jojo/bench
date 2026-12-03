name: p06-next-state
description: Predict the complete state after one action.

## Transition rules

For any cell, check its pre-click value (0/1) and glyph type:
- **g1**:
  - 0: Toggle self and right neighbor
  - 1: Toggle self only
- **g2**:
  - 0: Toggle self and all adjacent cells
  - 1: Toggle self only
- **g3**:
  - 0: Toggle self only
  - 1: Toggle self and adjacent cells

Apply changes simultaneously using pre-click values. Clip at boundaries. Do not infer rules for unresolved glyph-state combinations (e.g., g3=1, g2=1) without direct observation.