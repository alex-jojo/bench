# Valve Delta Vector Application for Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on pre-defined delta vectors for comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. **Identify Valve**: Confirm the activated valve (V2 in this case).
2. **Determine Comparison Case**: Compare connected tanks (B and C) to determine the comparison case (HIGH, EQUAL, or LOW).
3. **Retrieve Delta Vector**: Use the pre-defined delta vector for V2-HIGH case: `[0, 0, 0, +1]`.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector and clamp values to zero if negative.

## Retrieved Lessons
- **Valve Delta Vectors**: For V2-HIGH, the delta vector is `[0, 0, 0, +1]` (confirmed by `state-prediction-tk03-h10` and `valve-delta-vector-application`).
- **Comparison Logic**: For V2 (B-C), HIGH means B > C (observed in initial state: B=9, C=5).
- **Simultaneous Updates**: All four tanks are updated at once using the delta vector, with no tank level below zero.

## Execution Checklist
- **Valve Identification**: Confirmed as V2.
- **Comparison Case**: B (9) > C (5) → HIGH.
- **Delta Vector**: `[0, 0, 0, +1]` (applies to all four tanks).
- **Apply Updates**:
  - A: `max(0, 4 + 0) = 4`
  - B: `max(0, 9 + 0) = 9`
  - C: `max(0, 5 + 0) = 5`
  - D: `max(0, 7 + 1) = 8`

## Cautions
- Assumes delta rules are available for the specified valve and comparison case.
- No negative values in this case, so clamping is not needed.
- Only V2 is active; other valves remain inactive.