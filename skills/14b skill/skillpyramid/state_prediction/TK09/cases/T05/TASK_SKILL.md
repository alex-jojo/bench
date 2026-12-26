# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve, using pre-defined delta vectors for each valve-comparison case combination.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the relevant tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the pre-defined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk09-h13**: V2 (B-C) in HIGH (B > C) uses delta [0, +1, -1, +1]
- From **state-prediction-tk09-h04**: V2 (B-C) in HIGH (B > C) uses delta [0, +1, -1, +1]
- From **state-prediction-tk09-h14**: V2 (B-C) in HIGH (B > C) uses delta [0, +1, -1, +1]

## Execution Checklist
1. Confirm valve assignment:
   - V2 operates on tanks B and C
2. Determine comparison case:
   - Before state: [8, 8, 0, 9]
   - B (8) > C (0) → HIGH
3. Apply delta vector for V2-HIGH:
   - A: 8 + 0 = 8
   - B: 8 + 1 = 9
   - C: 0 - 1 = 0 (clamped from -1)
   - D: 9 + 1 = 10
4. Final state: [8, 9, 0, 10]

## Cautions
- No evidence exists for V2 in EQUAL or LOW cases
- Delta vectors are fixed but may not generalize to untested scenarios
- Negative values must be clamped to zero
- Always verify against the most recent environment feedback

Current observations and environment feedback always override this skill.