# State Prediction for P11: Clicking g3 Cell I

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking glyph g3 on cell I (row 3, column 3) with value 1 in instance P11.

## Possible Strategies
Apply glyph-specific transition rules for g3, considering the clicked cell's value (1) and its neighbors, using simultaneous updates from the original board state.

## Retrieved Lessons
- **cell-toggle**: Toggles the clicked cell's value between 0 and 1 without affecting neighbors.
- **state-prediction-p11-h14**: For g3, clicking any cell triggers the `cell-toggle` skill regardless of the initial state. If the value is 1, only the clicked cell is toggled.
- **state-prediction-p11-h16**: For g3, if the original value is 1, only the clicked cell toggles; if 0, the cell to the right also toggles (if within bounds).

## Execution Checklist
1. **Identify the clicked cell**: Button I (row 3, column 3) with value 1.
2. **Check the glyph rule for g3**: 
   - When value is 1, toggle only the clicked cell (per state-prediction-p11-h14).
   - No effect on neighboring cells (since value is 1, not 0).
3. **Apply the toggle**:
   - Original value of I is 1 → toggle to 0.
   - No changes to other cells (no neighbor toggles for g3 when value is 1).
4. **Boundary clipping**: I is in the last column; no right neighbor exists.
5. **Simultaneous update**: Use the original board state (100010011) to apply changes.

## Cautions
- Transition rules for g3 when clicking value 1 are based on observed behavior in state-prediction-p11-h14. Conflicting rules in other skills (e.g., toggling right cell) may indicate edge cases or data inconsistencies.
- Ensure all changes are applied simultaneously using the original board state before the click.

Current observations and environment feedback always override this skill.