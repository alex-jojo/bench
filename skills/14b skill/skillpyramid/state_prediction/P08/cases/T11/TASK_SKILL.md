# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 grid state after clicking a specific cell with glyph g3, applying the toggle-cell-value operation and glyph-specific neighbor rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its pre-click value (0)
2. Apply the toggle-cell-value operation to invert the cell's value
3. Check if the glyph-specific rule requires additional neighbor toggles
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-value**: Provides the base operation to invert a cell's value between 0 and 1
- **state-prediction-p08-h18**: Confirms that for g3 cells, only when the original value is 1 does the right neighbor get toggled
- **state-prediction-p08-h11**: Clarifies that for g3 cells with original value 0, no neighbor toggles occur

## Execution Checklist
1. Confirm the clicked cell (A) has value 0 and glyph g3
2. Apply toggle-cell-value operation to cell A (0 → 1)
3. Check if original value was 1 (it was 0) → no neighbor toggles required
4. Update the board state with the changed value at position A
5. Clip changes at board boundaries (no out-of-grid modifications)
6. Maintain all other cells unchanged

## Cautions
- Only g3 has neighbor interaction rules, and they only apply when original value is 1
- All changes must be applied simultaneously using the original board state
- Boundary clipping prevents modifying cells outside the 3x3 grid

Current observations and environment feedback always override this skill.