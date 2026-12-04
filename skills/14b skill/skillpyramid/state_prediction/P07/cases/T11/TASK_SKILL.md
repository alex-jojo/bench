# State Prediction for P07 Click on g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 button (E) in a 3x3 grid, applying glyph-specific toggle rules based on the clicked cell's value (0 or 1).

## Possible Strategies
Apply glyph-specific transition rules for g3: when clicked, toggle the cell and its left neighbor (if within bounds), regardless of the clicked cell's initial value. Use the original board state for simultaneous updates and clip at boundaries.

## Retrieved Lessons
- **cell-self-toggle**: Provides base toggle mechanism for individual cells when neighbor interactions are excluded.
- **state-prediction-p07-h16**: Demonstrates application pattern for P07 instance, showing that g3 toggles itself and left neighbor when clicked.
- **state-prediction-p07-h15**: Confirms that clicking g3 toggles itself and left neighbor regardless of value, with boundary clipping.

## Execution Checklist
1. **Identify the clicked cell**: E (row 2, column 2) with glyph g3.
2. **Check the clicked cell's value**: 0 (from input).
3. **Apply glyph-specific rule for g3**: Toggle the clicked cell (E) and its left neighbor (D) if within bounds.
4. **Use original board state**: Ensure all changes are applied simultaneously using the original values.
5. **Clip at boundaries**: If the left neighbor is out of bounds (e.g., column 1), only toggle the clicked cell.
6. **Generate new board state**: Flip D and E from 0→1, leaving other cells unchanged.

## Cautions
- Transition rules for g3 are consistent across evidence, but untested scenarios (e.g., edge cases) should be validated.
- Always use the original board state for simultaneous updates to avoid chained effects.
- Boundary clipping applies: column 1 has no left neighbor, so only toggle the clicked cell.

Current observations and environment feedback always override this skill.