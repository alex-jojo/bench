# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve with a given comparison case.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and its connected tanks
2. Compare the connected tanks to determine the comparison_case (HIGH/EQUAL/LOW)
3. Retrieve the fixed delta vector for the valve and comparison_case
4. Apply the delta to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **Valve V1 (A-B) HIGH**: Delta = [-1, 0, 0, 0] (from state-prediction-tk02-h04)
- **Valve V2 (B-C) LOW**: Delta = [-1, +1, 0, +1] (from valve-low-delta-v1-v2-v3)
- **Valve V3 (C-D) LOW**: Delta = [-1, 0, -1, 0] (from valve-low-delta-v1-v2-v3)
- All deltas are applied to all four tanks simultaneously (from state-prediction-tk02-h06)
- Negative values are clamped to zero (from state-prediction-tk02-h02)

## Execution Checklist
1. **Identify Valve**: Confirm action is V1
2. **Determine Comparison Case**: 
   - Compare A (9) and B (4) → A > B → HIGH
3. **Retrieve Delta Vector**: 
   - For V1 HIGH → [-1, 0, 0, 0]
4. **Apply Delta**:
   - A: 9 + (-1) = 8
   - B: 4 + 0 = 4
   - C: 0 + 0 = 0
   - D: 0 + 0 = 0
5. **Clamp Values**: All values are non-negative

## Cautions
- Assumes delta vectors are correctly defined for all comparison cases
- Does not handle missing rule data
- Requires correct initial comparison_case determination
- Deltas are applied to all tanks even if not directly connected

Current observations and environment feedback always override this skill.