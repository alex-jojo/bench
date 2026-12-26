# Board State Prediction for P09 (g3 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P09 when clicking a g3 cell with known value

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using original board values and the rule table for the glyph

## Retrieved Lessons
- From state-prediction-p09-h11: Confirmed that g3 cells flip only themselves regardless of original value (0 or 1)
- From state-prediction-p09-h08: Validated that g3 has no neighbor effects
- From state-prediction-p09-h17: Confirmed simultaneous update application using original values

## Execution Checklist
1. Identify clicked cell (G) and its glyph (g3)
2. Confirm original value (0) from board state "011100010"
3. Apply g3 rule: Flip only the clicked cell (G)
4. Maintain all other cells at their original values
5. Construct new board state string with updated value

## Cautions
- No neighbor effects for g3 clicks
- Always use original board values for calculations
- Ensure proper position mapping (A=0, B=1, ..., I=8)
- No chained clicks or secondary effects

Current observations and environment feedback always override this skill.