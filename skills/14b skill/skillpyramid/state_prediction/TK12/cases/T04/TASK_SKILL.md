# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Apply the valve-specific delta vector for the identified comparison case
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors are specific to valve-comparison pairs and must be applied simultaneously to all four tanks.
- From **state-prediction-tk12-h16**: For V1 with LOW comparison (A < B), the delta vector is [-1, 0, +1, 0].
- From **valve-action-comparison-based-prediction**: The comparison case must be determined before applying any delta vector.

## Execution Checklist
1. Confirm the valve being opened (V1 in this case)
2. Compare the connected tanks (A and B for V1): 
   - A = 3, B = 8 → A < B → LOW comparison
3. Apply the delta vector for V1-LOW: [-1, 0, +1, 0]
   - A: 3 + (-1) = 2
   - B: 8 + 0 = 8
   - C: 6 + 1 = 7
   - D: 6 + 0 = 6
4. Clamp any negative values to zero (not needed here)
5. Verify all levels are non-negative and match expected changes

## Cautions
- Only the specified valve opens; other valves remain inactive.
- Delta vectors are specific to each valve-comparison pair; do not assume universal rules.
- Negative tank levels must be clamped to zero.
- This solution assumes the rule table includes V1-LOW as [-1, 0, +1, 0], based on state-prediction-tk12-h16.

Current observations and environment feedback always override this skill.