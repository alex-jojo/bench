# Predict G3 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph (button B) when the clicked cell value is 0, using glyph-specific transition rules

## Possible Strategies
Apply glyph-specific transition rules for g3: when clicked on 0, flip self and left neighbor (if exists). Use original board state for simultaneous updates.

## Retrieved Lessons
- From **state-prediction-p07-h08**: g3 cells clicked on 0 flip self and left neighbor
- From **state-prediction-p07-h09**: g3 cells clicked on 0 flip self only (conflicting with h08)
- From **state-prediction-p07-h17**: g3 cells clicked on 0 have unknown effect

## Execution Checklist
1. Confirm clicked cell (B) has glyph g3 and value 0
2. Identify left neighbor (A) of clicked cell
3. Flip clicked cell (B) from 0 → 1
4. Flip left neighbor (A) from 1 → 0 (based on h08 rule)
5. Leave all other cells unchanged
6. Apply changes simultaneously using original board state

## Cautions
- Conflicting evidence exists about g3 behavior when clicked on 0
- Rule from h08 (flip self + left) may not align with h09 (flip self only)
- Always use original board values for simultaneous updates
- Boundary checks required for edge cells (no left neighbor for column 1)

Current observations and environment feedback always override this skill.