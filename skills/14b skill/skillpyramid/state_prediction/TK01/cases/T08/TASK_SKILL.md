# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A, B, C, D after opening a specified valve, using valve-specific delta vectors based on tank comparison states (HIGH, LOW, EQUAL).

## Possible Strategies
1. Identify the valve (V1, V2, V3) and its assigned tanks
2. Compare the assigned tanks to determine the comparison case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-comparison case pair
4. Apply the delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- From "valve-action-rule-application-based-on-tank-comparisons": 
  - Use max(0, before[i] + delta[i]) to compute new levels
  - Delta vectors vary by valve and comparison case
- From "state-prediction-tk01-h15": 
  - V3 in EQUAL case increases D by 1 (e.g., [8,4,8,8] → [8,4,8,9])
- From "state-prediction-tk01-h14": 
  - Negative levels must be clamped to zero

## Execution Checklist
1. Confirm valve is V3 and assigned tanks are C and D
2. Verify comparison case is EQUAL (C = D)
3. Apply delta vector [0, 0, 0, +1] to all tanks:
   - A: 5 + 0 = 5
   - B: 3 + 0 = 3
   - C: 7 + 0 = 7
   - D: 7 + 1 = 8
4. Clamp any negative values to zero (not needed here)
5. Return final levels [5, 3, 7, 8]

## Cautions
- This solution assumes the delta vector for V3 in EQUAL case is [0, 0, 0, +1] based on observed patterns
- Unobserved cases (e.g., V3 in HIGH or LOW) require additional testing
- Always verify against environment feedback if available

Current observations and environment feedback always override this skill.