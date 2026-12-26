# State Prediction for Instance P08 (g3 Click on 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 0 in Instance P08

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell based on pre-click state, using simultaneous updates with original board values

## Retrieved Lessons
- **state-prediction-p08-h12**: Confirms that clicking g3 with value 0 flips only the self (no neighbors affected)
- **state-prediction-p08-h04**: Shows consistent self-flip behavior for g3 in observed cases
- **state-prediction-p08-h14**: Confirms self-flip for all glyphs regardless of value in observed data

## Execution Checklist
1. Identify the clicked cell (A) and its glyph (g3)
2. Confirm the clicked cell's value is 0 (from initial observation)
3. Apply the rule for g3 when clicked on 0: flip the clicked cell only
4. Leave all other cells unchanged (no neighbor effects)
5. Construct the new board state using original values for all cells except the clicked one

## Cautions
- This rule applies only to g3 cells with value 0
- No neighbor changes are expected for this specific case
- All updates must be applied simultaneously using original board values
- This solution assumes no chained clicks or additional rules beyond what's provided

Current observations and environment feedback always override this skill.