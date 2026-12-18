# Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts tank levels after opening a valve (V1, V2, or V3) by applying predefined delta vectors based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V1/V2/V3) and its connected tanks.
2. Compare the levels of connected tanks to determine the comparison case (HIGH/EQUAL/LOW).
3. Retrieve the delta vector for the valve-comparison pair.
4. Apply the delta vector to all four tanks simultaneously with clamping.

## Retrieved Lessons
- **Valve V2 HIGH Case:** Delta vector `[+1, -1, 0, -1]` (A increases by 1, B decreases by 1, D decreases by 1; C remains unchanged).
- **Clamping Rule:** If any tank level becomes negative after applying the delta, set it to zero.

## Execution Checklist
- **Valve Identification:** Confirm the action is V2.
- **Comparison Case:** Verify B (7) > C (2) → HIGH.
- **Delta Vector Application:** Apply `[+1, -1, 0, -1]` to [8, 7, 2, 0].
- **Clamping:** Ensure D (0 -1 = -1) is clamped to 0.

## Cautions
- Assumes delta vectors are predefined and consistent for the given comparison case.
- Ensure all four tanks are updated simultaneously with the delta vector.
- No partial updates; all deltas are applied at once.

Current observations and environment feedback always override this skill.