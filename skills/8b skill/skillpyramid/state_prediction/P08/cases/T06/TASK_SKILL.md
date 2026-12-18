# Button Click State Prediction for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g1 when the clicked cell is 0, applying glyph-specific transition rules and neighbor interactions.

## Possible Strategies
1. Confirm the clicked cell (B) has glyph g1 and initial value 0.
2. Apply g1's transition rules using the original board state.
3. Calculate new board state with simultaneous updates.

## Retrieved Lessons
- **toggle-cell-value**: Flips the clicked cell's value (0↔1) without affecting neighbors.
- **state-prediction-p08-h14**: For g1, if original value was 0, toggle the cell directly below.
- **state-prediction-p08-h16**: Glyph-specific rules delegate to toggle-cell-value while handling boundary conditions.

## Execution Checklist
1. **Identify Glyph**: Confirm button B has glyph g1.
2. **Check Value**: Verify clicked cell value is 0.
3. **Apply Rule**: Toggle cell B (0→1) and toggle cell directly below (E, 0→1).
4. **Boundary Handling**: Ensure no out-of-bound changes.
5. **Simultaneous Update**: Apply changes using original board state.

## Cautions
- Assumes rules apply simultaneously with original state.
- Requires exact neighbor_table_00_01_10_11 interpretation.
- No neighbor changes if out-of-bounds.

Current observations and environment feedback always override this skill.