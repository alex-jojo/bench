# Valve State Prediction for Water Level Changes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a specified valve (V1, V2, or V3) using predefined delta vectors for comparison states between connected tanks, with negative values clamped to zero.

## Possible Strategies
1. Identify the valve (V3 in this case) and its connected tanks (C and D)
2. Determine the comparison case (LOW for C < D)
3. Apply the predefined delta vector for V3-LOW case [-1, 0, -1, 0]
4. Clamp any negative values to zero

## Retrieved Lessons
- From **valve-delta-application**: Core logic for applying delta vectors and clamping negatives
- From **state-prediction-tk02-h10**: Confirmed V3-LOW delta vector [-1, 0, -1, 0]
- From **state-prediction-tk02-h03**: Verified V3-LOW delta pattern across multiple trajectories

## Execution Checklist
1. Confirm valve is V3 (connected to C and D)
2. Verify comparison case is LOW (C < D)
3. Apply delta vector [-1, 0, -1, 0] to all four tanks:
   - A: 9 + (-1) = 8
   - B: 6 + 0 = 6
   - C: 7 + (-1) = 6
   - D: 9 + 0 = 9
4. Clamp any negative values to zero (not needed here)
5. Return final levels [8, 6, 6, 9]

## Cautions
- Only applies to V3-LOW case with C < D
- Requires accurate comparison state determination
- Delta vectors are specific to each valve-comparison pair
- Negative levels are clamped to zero as required

Current observations and environment feedback always override this skill.