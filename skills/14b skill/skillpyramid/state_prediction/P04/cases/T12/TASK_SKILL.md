# Predict Next Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for grid-based transition rules when clicking a g2 cell with value 1.

## Possible Strategies
Apply the glyph-specific transition rule for g2 when clicking a cell with value 1, using the original board state and respecting boundary constraints.

## Retrieved Lessons
- **state-prediction-p04-h01**: When a g2 cell is 1 before the click, it flips to 0 and the cell to its right flips to 1.
- **state-prediction-p04-h08**: Clicking a g2 cell toggles itself and the cell to its right (if within bounds).
- **state-prediction-p04-h16**: Clicking a g2 cell with value 1 flips it to 0 and its right neighbor to 1.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) with glyph g2.
2. **Check the clicked cell's value**: The initial board state is `001001010`, so H (position 8) has value `1`.
3. **Apply the g2 rule for value 1**:
   - Flip the clicked cell (H) from `1` to `0`.
   - Flip the right neighbor (I) from `0` to `1`.
4. **Compute the new board state**:
   - Original: `0 0 1 0 0 1 0 1 0`
   - After changes: `0 0 1 0 0 1 0 0 1`
   - Final state: `001001001`
5. **Respect boundary constraints**: I is the rightmost cell (column 3), so no further neighbors are affected.

## Cautions
- Ensure changes are applied simultaneously using the original board state.
- Confirm that the clicked cell is indeed `1` before applying the rule.
- Do not assume chained effects or interactions beyond the specified rule.

Current observations and environment feedback always override this skill.