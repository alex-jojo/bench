# Valve State Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison states between connected tanks and predefined delta rules.

## Possible Strategies
1. Identify the specified valve and its connected tank pairs:
   - V1: A-B
   - V2: B-C
   - V3: C-D
2. Determine the comparison case (HIGH, EQUAL, LOW) between the connected tanks
3. Retrieve the predefined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any resulting negative values to zero

## Retrieved Lessons
- valve-delta-application: Core logic for applying delta vectors and clamping negative values
- state-prediction-tk02-h10: Confirmed delta vector for V1 EQUAL case [+1, 0, 0, -1]
- state-prediction-tk02-h09: Additional validation of V1 EQUAL case delta rules

## Execution Checklist
1. Confirm the specified valve is V1
2. Verify the comparison case is EQUAL (A = B)
3. Apply delta vector [+1, 0, 0, -1] to all tanks:
   - A: 6 + 1 = 7
   - B: 6 + 0 = 6
   - C: 6 + 0 = 6
   - D: 2 + (-1) = 1
4. Check for negative values (none in this case)
5. Return final levels [7, 6, 6, 1]

## Cautions
- Only applies to V1 with EQUAL comparison case
- Requires access to predefined delta rules for other valves and cases
- Assumes simultaneous application of delta changes
- Negative values must be explicitly clamped to zero if they occur

Current observations and environment feedback always override this skill.