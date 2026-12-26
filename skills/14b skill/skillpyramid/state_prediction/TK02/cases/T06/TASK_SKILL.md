# Valve State Prediction for Tank Configuration TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison states between connected tanks and predefined delta rules.

## Possible Strategies
1. Identify the specified valve and its connected tanks
2. Compare the connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Apply the predefined delta vector for the valve and comparison case
4. Clamp any resulting negative values to zero

## Retrieved Lessons
- **valve-delta-application**: Core logic for applying delta vectors and clamping negatives
- **state-prediction-tk02-h10**: Shared application logic with tested delta rules for V2 HIGH case [-1, 0, 0, 0]

## Execution Checklist
1. Confirm valve is V2 (connected to B and C)
2. Verify comparison case is HIGH (B > C)
3. Apply delta vector [-1, 0, 0, 0] to all four tanks:
   - A: 1 + (-1) = 0
   - B: 7 + 0 = 7
   - C: 4 + 0 = 4
   - D: 8 + 0 = 8
4. Clamp any negative values to zero (none needed in this case)

## Cautions
- Only applies to tested comparison cases (V2 HIGH is explicitly defined)
- Requires access to predefined delta rules for the specific valve and comparison case
- Assumes no concurrent valve operations

Current observations and environment feedback always override this skill.