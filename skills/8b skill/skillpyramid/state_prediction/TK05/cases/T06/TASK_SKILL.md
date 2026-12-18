# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta rules for comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. **Identify Valve**: Confirm the valve action (V1 in this case).
2. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (A vs B for V1). Since the comparison is HIGH (A > B), use the corresponding delta vector.
3. **Apply Delta Vector**: Use the predefined delta for V1 and HIGH case: [-1, +1, 0, +1].
4. **Update Levels**: Calculate new levels for all four tanks simultaneously using `max(0, before[i] + delta[i])`.

## Retrieved Lessons
- **Valve Delta Rules**: For V1 HIGH, the delta vector is [-1, +1, 0, +1] (from `valve-delta-rule-comparison-cases`).
- **Simultaneous Updates**: All four tanks are updated with the delta vector, regardless of valve connectivity.
- **Clamping**: Ensure no tank level drops below zero.

## Execution Checklist
- **Valve Action**: V1 (A-B connection).
- **Comparison Case**: HIGH (A > B) as given.
- **Delta Vector**: [-1, +1, 0, +1] for V1 HIGH.
- **Before State**: [5, 2, 3, 6].
- **Calculations**:
  - A: 5 + (-1) = 4
  - B: 2 + 1 = 3
  - C: 3 + 0 = 3
  - D: 6 + 1 = 7
- **Clamping Check**: All values ≥ 0, no adjustments needed.

## Cautions
- Ensure the comparison case is calculated from the original `before` state, not updated values.
- Apply all deltas simultaneously to maintain consistency.
- Verify the delta vector matches the specified valve and comparison case.

Current observations and environment feedback always override this skill.