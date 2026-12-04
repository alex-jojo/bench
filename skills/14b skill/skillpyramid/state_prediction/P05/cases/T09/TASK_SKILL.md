# Predict Next State for Instance P05 (Glyph g3, Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for instance P05 when clicking a glyph g3 cell with pre-click value 0

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell based on its pre-click value (0 or 1), using simultaneous updates to the original board state

## Retrieved Lessons
- From state-prediction-p05-h12: Glyph g3 cells with value 0 toggle only themselves (no neighbor effects)
- From state-prediction-p05-h09: Confirmed that g3 cells with value 0 only toggle themselves
- From state-prediction-p05-h04: Additional confirmation that g3 cells with value 0 do not affect right neighbors

## Execution Checklist
1. Verify the clicked cell (E) has value 0 from the initial board state "101000101"
2. Confirm the clicked cell's glyph is g3 (buttons D, E, F, I)
3. Apply the rule: Toggle only the clicked cell (E) from 0→1
4. Leave all other cells unchanged
5. Clip updates at board boundaries (no out-of-bound effects)
6. Apply changes simultaneously using the original board state

## Cautions
- This rule applies only when the clicked cell has value 0
- Rules for g3 cells with value 1 involve toggling the right neighbor
- All changes must be applied simultaneously to the original state
- No chained clicks or secondary effects are triggered

Current observations and environment feedback always override this skill.