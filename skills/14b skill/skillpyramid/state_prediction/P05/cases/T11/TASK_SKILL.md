# State Prediction for P05 - Clicking g1 (Button F)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g1 (button F) on instance P05 when the clicked cell value is 1.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on its pre-click value (0 or 1), using original board state for simultaneous updates.

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirms g1 cells with value 1 toggle themselves and the cell directly below (row+1, same column).
- **state-prediction-p05-h09**: Observes g1 cells toggling themselves and the cell below when value is 1 (e.g., clicking B (1) toggled B and E).

## Execution Checklist
1. **Identify the clicked cell**: Button F (row 2, column 3), glyph g1.
2. **Check pre-click value**: Value is 1 (as given in task instruction).
3. **Apply transition rule for g1 (value 1)**:
   - Toggle the clicked cell (F) itself.
   - Toggle the cell directly below (I, row 3, column 3).
4. **Clip at board boundaries**: I is within bounds (row 3, column 3).
5. **Update board state simultaneously** using original values:
   - Original board: 111111010 (A-I: 1,1,1,1,1,1,0,1,0)
   - Toggle F (position 6) from 1 → 0
   - Toggle I (position 9) from 0 → 1

## Cautions
- Rules for g1 when value is 0 are untested in this instance.
- Ensure all changes are applied simultaneously using the original board state.
- Do not trigger chained clicks or apply rules to cells outside the board boundaries.

Current observations and environment feedback always override this skill.