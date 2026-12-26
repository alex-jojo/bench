# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases (HIGH, LOW, EQUAL) and predefined delta rules.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the valve-case specific delta vector from observed rules
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- From **valve-comparison-delta-application**: Delta vectors must be applied to all four tanks simultaneously, with non-negative clamping.
- From **state-prediction-tk11-h01**: For V1-HIGH case, the delta vector is [0, +1, 0, 0] (only B increases by 1).
- From **state-prediction-tk11-h18**: Confirmed that V1-HIGH increases B by 1 with no other changes.

## Execution Checklist
1. Identify the valve (V1) and its assigned tanks (A and B)
2. Confirm the comparison case (HIGH) by verifying A > B (7 > 6)
3. Retrieve the delta vector for V1-HIGH: [0, +1, 0, 0]
4. Apply the delta vector to all tanks:
   - A: 7 + 0 = 7
   - B: 6 + 1 = 7
   - C: 7 + 0 = 7
   - D: 4 + 0 = 4
5. Clamp any negative values (none needed here)
6. Verify all levels are non-negative and match expected behavior

## Cautions
- Only applies to observed cases (V1-HIGH is supported)
- Does not handle unobserved cases (e.g., V1-EQUAL or V1-LOW)
- Assumes comparison case is already determined
- Relies on predefined delta vectors from observed trajectories

Current observations and environment feedback always override this skill.