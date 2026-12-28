# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a single valve, based on the comparison of its assigned tanks and predefined delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the assigned tanks before opening the valve
3. Retrieve the delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks
5. Clamp any negative values to zero

## Retrieved Lessons
- Delta vectors are determined by the comparison of assigned tanks (HIGH, EQUAL, LOW)
- Valve V1 affects tanks A and B
- Delta vectors are applied simultaneously to all four tanks
- Negative values are clamped to zero
- For V1 in EQUAL case, delta vector is [1, 1, 0, -1] (from state-prediction-tk07-h05)

## Execution Checklist
1. Identify valve action (V1 in this case)
2. Compare assigned tanks (A and B for V1)
3. Determine comparison case (EQUAL in this case)
4. Retrieve delta vector for V1 and EQUAL case: [1, 1, 0, -1]
5. Apply delta vector to all four tanks:
   - new_A = max(0, 3 + 1) = 4
   - new_B = max(0, 3 + 1) = 4
   - new_C = max(0, 4 + 0) = 4
   - new_D = max(0, 9 + (-1)) = 8
6. Output resulting levels [4, 4, 4, 8]

## Cautions
- Delta vectors depend on the rule table provided in the environment
- Comparison case must be correctly evaluated (HIGH, EQUAL, LOW)
- Negative values must be clamped to zero
- This skill assumes the rule table is available and correctly formatted

Current observations and environment feedback always override this skill.