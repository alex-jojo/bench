# Tank Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on pre-opening comparisons between connected tanks.

## Possible Strategies
1. Verify the comparison state between connected tanks (HIGH/EQUAL/LOW) using the provided before levels.
2. Apply valve-specific adjustment rules for the specified valve and comparison result.
3. Simultaneously update all affected tanks' levels and clamp any negative values to zero.

## Retrieved Lessons
- **Valve V2 (B-C) EQUAL adjustment**: 
  - A decreases by 1
  - C increases by 1
  - D decreases by 1
  - (From state-prediction-tk05-h06 and state-prediction-tk05-h12)

## Execution Checklist
- **Verify Comparison**: Confirm B and C levels match (EQUAL) before V2 activation.
- **Apply Adjustments**:
  - A = 9 - 1 = 8
  - C = 5 + 1 = 6
  - D = 7 - 1 = 6
  - B remains unchanged at 5
- **Clamp Values**: All levels are non-negative, no clamping needed.

## Cautions
- Assumes fixed adjustment patterns for valves; requires exact comparison state verification before applying changes.
- Other valves remain inactive during this operation.
- Unresolved cases (e.g., V2 HIGH/LOW) are not applied here.

Current observations and environment feedback always override this skill.