# State Prediction for g1 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell (button I) with value 0 in instance P07, applying glyph-specific transition rules.

## Possible Strategies
Apply the `cell-self-toggle` mechanism for g1 cells when the clicked cell is 0, flipping its value while leaving all other cells unchanged.

## Retrieved Lessons
- **cell-self-toggle**: Toggle mechanism for individual cells (0↔1) without affecting neighbors.
- **state-prediction-p07-h16**: Confirms g1 cells toggle themselves when clicked (0→1) with no neighbor effects.
- **state-prediction-p07-h12**: Validates that g1 rules use `cell-self-toggle` for self-only toggles.

## Execution Checklist
1. **Verify clicked cell value**: Confirm the clicked cell (I) is 0 using the initial observation.
2. **Apply g1 rule for 0-value cells**: Toggle the clicked cell's value from 0 to 1 using `cell-self-toggle`.
3. **Update board state**: 
   - Change cell I (position 9) from 0 to 1.
   - Leave all other cells (A-H) unchanged.
   - Apply changes simultaneously using the original board state.
4. **Clip at boundaries**: No neighbor interactions required for g1 cells when value is 0.

## Cautions
- Neighbor effects for g1 cells are not defined in retrieved skills; assume no changes.
- Do not assume chained transitions or additional rules beyond the observed behavior.
- Ensure the final board state uses the original state for simultaneous updates.

Current observations and environment feedback always override this skill.