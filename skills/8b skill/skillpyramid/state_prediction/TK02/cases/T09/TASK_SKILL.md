# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve with a confirmed comparison case, using standardized delta vectors for LOW cases.

## Possible Strategies
1. Identify the valve's connected tanks (V3 connects C and D)
2. Confirm the comparison case (C=1 < D=2 = LOW)
3. Apply the standardized delta vector for V3 LOW case: [-1, 0, -1, 0]
4. Clamp all values to ≥0 after applying deltas

## Retrieved Lessons
- For V3 LOW case, delta vector is [-1, 0, -1, 0] (from valve-low-delta-v1-v2-v3)
- All four tanks receive full delta vector simultaneously
- Negative values are clamped to 0

## Execution Checklist
- Verify valve action is V3
- Confirm C < D (1 < 2) for LOW case
- Apply delta [-1, 0, -1, 0] to [A, B, C, D]
- Clamp values: max(0, before + delta)
- Output final levels [A, B, C, D]

## Cautions
- Assumes delta vector availability for V3 LOW case
- Requires exact comparison case matching
- Non-connected tanks (A and B) still receive full delta vector

Current observations and environment feedback always override this skill.