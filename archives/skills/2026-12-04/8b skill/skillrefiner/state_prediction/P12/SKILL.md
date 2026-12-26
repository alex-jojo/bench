name: p12-next-state
description: Predict the complete state after one action.

## Transition rules

### Glyph-specific state-dependent transitions:
- **g1**: Clicking toggles:
  - If original state is 0: itself and adjacent cells (right/below)
  - If original state is 1: itself and cell below
- **g2**: Clicking toggles itself and adjacent cells (up/left/down) regardless of state
- **g3**: Clicking toggles itself regardless of state

### Application rules:
1. All changes apply simultaneously using the original board state
2. Clip at boundaries (ignore non-existent cells)
3. Do not trigger chained clicks
4. Preserve cell state (0/1) for all cells not affected by the action

### Validation:
- Rules apply only to the clicked cell's original state
- Neighbor interactions depend on glyph type and state
- Boundary cells follow the same rules as internal cells