# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve (V1, V2, or V3) based on comparison cases (HIGH, LOW, EQUAL) between connected tanks, applying predefined delta vectors with nonnegative clamping.

## Possible Strategies
1. Identify valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine case (HIGH, LOW, EQUAL)
3. Retrieve valve-case specific delta vector from predefined rules
4. Apply delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- valve-comparison-delta-application: Provides standardized delta application with clamping behavior
- state-prediction-tk11-h14: Confirms V2-HIGH case reduces D by 1
- state-prediction-tk11-h01: Validates V2-HIGH delta as [0, 0, 0, -1]

## Execution Checklist
1. Confirm valve assignment (V2 → B-C comparison)
2. Verify comparison case (HIGH → B > C)
3. Apply delta vector [0, 0, 0, -1] to all tanks:
   - A: 4 + 0 = 4
   - B: 8 + 0 = 8
   - C: 5 + 0 = 5
   - D: 4 + (-1) = 3
4. Clamp any negative values (none needed here)
5. Return final levels [4, 8, 5, 3]

## Cautions
- Only applies to observed cases (V2-HIGH is validated)
- Unobserved cases (V2-LOW/EQUAL) require different rules
- Assumes delta vectors are predefined and accurate
- Clamping behavior must be explicitly applied

Current observations and environment feedback always override this skill.