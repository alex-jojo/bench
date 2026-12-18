# Valve Level Prediction (TK07)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve with a given comparison case, using pre-defined delta rules for valve actions.

## Possible Strategies
1. Confirm the specified valve (V2) and its connected tanks (B and C)
2. Verify the comparison case (EQUAL) between B and C
3. Retrieve the delta vector for V2/EQUAL from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V2 (B-C) EQUAL case delta**: [-1, 0, 0, +1] (from state-prediction-tk07-h14 and h16)
- **Delta application rules**: All updates must be applied simultaneously to all four tanks
- **Clamping rule**: Any tank level below zero is set to zero

## Execution Checklist
1. **Confirm Valve**: V2 is specified to open
2. **Verify Comparison**: B (4) and C (4) are equal
3. **Apply Delta Vector**: 
   - A: 2 + (-1) = 1
   - B: 4 + 0 = 4
   - C: 4 + 0 = 4
   - D: 4 + 1 = 5
4. **Clamp Values**: All values are non-negative
5. **Final Levels**: [1, 4, 4, 5]

## Cautions
- Assumes delta rules are pre-defined for V2/EQUAL case
- Requires exact match between valve/action and comparison_case
- Simultaneous updates must be applied to all tanks

Current observations and environment feedback always override this skill.