# State Prediction for P06 - Click g3 at F (value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 at position F (row 2, column 3) when the cell value is 1, using the initial state "000011111".

## Possible Strategies
Apply the glyph-specific transition rule for g3: toggle the clicked cell (F) from 1 to 0, with no effect on neighboring cells. Use the original board state for simultaneous updates and clip changes at board boundaries.

## Retrieved Lessons
- **state-prediction-p06-h03**: Confirms g3 toggles itself when clicked, regardless of value (but evidence shows 1→0 only).
- **state-prediction-p06-h11**: Shows g3 toggles itself (e.g., F:1→0 in step 5).
- **state-prediction-p06-h18**: Observes g3 toggles itself when 1 (e.g., B:1→0 in step 3), but no effect when 0 (e.g., D:0→0 in step 5).

## Execution Checklist
1. **Identify clicked cell**: F (row 2, column 3), value 1, glyph g3.
2. **Apply g3 rule**: Toggle F from 1 to 0. No other cells are affected.
3. **Clip changes**: Ensure no out-of-bounds modifications (F is column 3, no right neighbor).
4. **Update board**: Use original state "000011111" for simultaneous updates.

## Cautions
- g3 rules are confirmed only for value 1 (toggle to 0). No evidence for value 0 behavior.
- No neighboring cells are affected by g3 clicks.
- Always use the original board state for simultaneous updates.

Current observations and environment feedback always override this skill.