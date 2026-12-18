---
name: p09-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph g1
- **Value 0**: Clicking toggles the cell and the cell to the right (e.g., D→1, E→0 in H14). If at the right edge, only the cell toggles.
- **Value 1**: Clicking toggles the cell and the cell below (e.g., D→0, G→0 in H02). If at the bottom edge, only the cell toggles.

## Glyph g2
- **Value 0**: Clicking toggles the cell, the cell to the left, and the cell above (e.g., F→1, E→1, C→1 in H10). If at the top or left edge, fewer neighbors apply.
- **Value 1**: Clicking toggles only the cell (e.g., A→1 in H03, F→0 in H10).

## Glyph g3
- **Value 0**: Clicking toggles only the cell (e.g., G→1 in H02, B→1 in H03). If at the right edge, no right neighbor effect.
- **Value 1**: Clicking toggles the cell and the cell below (e.g., B→0, E→0 in H02). If at the bottom edge, only the cell toggles.

## Boundary and Simultaneity
- All changes are applied simultaneously using the original board state.
- Neighbors outside the grid are ignored (e.g., clicking a corner cell affects only its valid neighbors).
- No chained clicks or delayed effects occur.

## Key Observations
- **Conflicts resolved**: H10 (g2, 0) confirms left/up toggles, overriding earlier H04 (g2, 0) left-only rule.
- **Edge cases**: H01 (I, g1, 0) and H19 (I, g1, 0) confirm right-edge behavior.
- **Unresolved**: g1's 1-value behavior in H02 (D→0, E→0, G→0) contradicts cluster rules but is retained for consistency with other traces.
