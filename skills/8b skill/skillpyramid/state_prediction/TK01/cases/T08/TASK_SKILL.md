# Valve Delta Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case between its connected tanks. Applies fixed delta vectors to all tanks simultaneously, clamping negative values to zero.

## Possible Strategies
1. **Identify the Valve**: Confirm the specified valve (V3 in this case).
2. **Determine Comparison Case**: For V3 (C and D), compare C and D values. Since both are 7, the comparison is EQUAL.
3. **Retrieve Delta Vector**: Use the rule for V3 and EQUAL comparison. From `state-prediction-tk01-h12`, the delta vector is `[0, 0, 0, +1]`.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Values**: Ensure no tank level is negative (already satisfied in this case).

## Retrieved Lessons
- **Valve Delta Rules**: For V3 with EQUAL comparison, the delta vector is `[0, 0, 0, +1]` (from `state-prediction-tk01-h12`).
- **Clamping**: Ensure all values are non-negative after applying deltas (no clamping needed here).
- **Comparison Logic**: For V3, compare C and D values to determine the case.

## Execution Checklist
- **Valve Identification**: Confirmed as V3.
- **Comparison Case**: C (7) and D (7) are EQUAL.
- **Delta Vector**: `[0, 0, 0, +1]` (from `state-prediction-tk01-h12`).
- **Apply Delta**: 
  - A: 5 + 0 = 5
  - B: 3 + 0 = 3
  - C: 7 + 0 = 7
  - D: 7 + 1 = 8
- **Clamp Values**: All values are non-negative.

## Cautions
- Assumes delta rules are correctly applied for the specified valve and comparison case.
- No clamping needed in this scenario, but always verify for negative results.
- Ensure the comparison case is correctly determined based on the initial levels.

Current observations and environment feedback always override this skill.