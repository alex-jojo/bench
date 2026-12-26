# State Prediction for P06 - Clicking Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P06 when clicking a glyph g2 cell with value 1

## Possible Strategies
Apply the glyph-specific transition rule for g2 cells: when a g2 cell is 1, toggle itself and its left neighbor (if in bounds). Use the original board state for simultaneous updates.

## Retrieved Lessons
- From state-prediction-p06-h11: g2 cells with value 1 toggle self and right neighbor (conflicting with other skills)
- From state-prediction-p06-h18: g2 cells with value 1 toggle self and left neighbor (supported by multiple observations)
- From state-prediction-p06-h19: g2 cells with value 1 toggle self and left neighbor (confirmed by trajectory steps)

## Execution Checklist
1. Confirm the clicked cell is C (row 1, column 3) with value 1
2. Identify glyph g2 transition rule: toggle self and left neighbor (B)
3. Apply to original board state 011111100:
   - Toggle B (row 1, column 2) from 1→0
   - Toggle C (row 1, column 3) from 1→0
4. Ensure boundary constraints: left neighbor B is within bounds
5. Apply changes simultaneously using original state values

## Cautions
- Conflicting rules exist for g2 cells (some skills suggest different neighbors)
- Only tested behavior for g2 cells with value 1 (value 0 behavior is unobserved)
- Always use original state values for simultaneous updates

Current observations and environment feedback always override this skill.