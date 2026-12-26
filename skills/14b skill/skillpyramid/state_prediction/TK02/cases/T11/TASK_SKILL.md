# Valve Action Prediction for TK02 Benchmark

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on predefined delta vectors for comparison cases (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
Apply the valve-specific delta vector derived from the comparison state of its connected tanks, using the shared delta application logic from retrieved skills. Clamp any negative values to zero.

## Retrieved Lessons
- **valve-delta-application**: Provides the core logic for applying delta vectors and clamping negative values to zero.
- **state-prediction-tk02-h10**: Defines the delta vectors for V1 (A-B) HIGH as [-1, 0, 0, 0], which is relevant to this task.
- **state-prediction-tk02-h06**: Shows that for V1, the delta vector depends on the comparison case (LOW, HIGH, etc.), which aligns with the current task's HIGH comparison.

## Execution Checklist
1. **Identify the valve**: The action is V1, which connects tanks A and B.
2. **Determine comparison case**: Compare A (9) and B (4). Since A > B, the comparison case is HIGH.
3. **Retrieve delta vector**: From state-prediction-tk02-h10, the delta vector for V1 (A-B) HIGH is [-1, 0, 0, 0].
4. **Apply delta vector**: Add the delta to each tank's level:
   - A: 9 + (-1) = 8
   - B: 4 + 0 = 4
   - C: 0 + 0 = 0
   - D: 0 + 0 = 0
5. **Clamp negatives**: No values are negative, so no clamping is needed.

## Cautions
- Ensure the delta vector is correctly retrieved based on the valve and comparison case.
- Only one valve can be active at a time; other valves remain inactive.
- Negative tank levels are not allowed and must be clamped to zero.

Current observations and environment feedback always override this skill.