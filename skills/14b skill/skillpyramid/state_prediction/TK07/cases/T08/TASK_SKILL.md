# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on pre-defined delta vectors for specific comparison cases.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) to be opened
2. Compare the assigned tanks for the valve (V1: A-B, V2: B-C, V3: C-D)
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Retrieve the corresponding delta vector from lower-level skills
5. Apply the delta vector to all four tanks simultaneously
6. Clamp any negative values to zero

## Retrieved Lessons
- From "valve-action-rules-based-on-tank-comparison": Delta vectors are specific to valve and comparison case, and must be retrieved from lower-level skills
- From "state-prediction-tk07-h06": For V3 with LOW comparison (C < D), the delta vector is [0, -1, 0, 0] (decreases B by 1)
- From "valve-action-prediction-framework": Only the specified valve is opened; other valves remain inactive

## Execution Checklist
1. Confirm the valve to open is V3
2. Compare tanks C (8) and D (9) → LOW (C < D)
3. Retrieve delta vector for V3 LOW case: [0, -1, 0, 0]
4. Apply delta to all tanks:
   - A: 6 + 0 = 6
   - B: 5 + (-1) = 4
   - C: 8 + 0 = 8
   - D: 9 + 0 = 9
5. Clamp any negative values to zero (not needed here)

## Cautions
- Requires explicit rule table for delta vectors; assumes no cross-tank interactions beyond specified valve
- Only the specified valve (V3) is opened; other valves remain inactive
- Negative tank levels are clamped to zero after applying changes

Current observations and environment feedback always override this skill.