# Board State Prediction for Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a specific cell with a known glyph and value for instance P06.

## Possible Strategies
Apply the transition rule for the clicked glyph to the original board state, using the cell's value (0 or 1) to determine neighbor modifications. For g1, flipping a 0 toggles the cell and its right neighbor; flipping a 1 toggles the cell and its right neighbor.

## Retrieved Lessons
- **state-prediction-p06-h03**: Confirms g1 rules: clicking a g1 cell with value 0 toggles it to 1 and the right neighbor to 0.
- **state-prediction-p06-h18**: Clarifies g1 consistently toggles itself and right neighbor regardless of value.
- **state-prediction-p06-h11**: Highlights boundary handling (no out-of-bounds modifications).

## Execution Checklist
1. Identify the clicked cell's position (E = row 2, column 2) and its glyph (g1).
2. Check the cell's value before the click (0).
3. Apply the g1 rule for value 0: Toggle the clicked cell (E) and its right neighbor (F).
4. Clip changes at board boundaries (no out-of-bounds modifications).
5. Update the board state with all changes applied simultaneously using the original state.

## Cautions
- Transition rules for g1 are well-established but must be applied strictly to the original board state.
- Ensure no chained clicks or intermediate state updates are considered.
- Boundary checks are critical (e.g., column 3 has no right neighbor).

Current observations and environment feedback always override this skill.