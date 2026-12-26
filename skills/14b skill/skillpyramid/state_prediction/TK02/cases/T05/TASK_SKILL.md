# Valve State Prediction for Tank Configuration TK02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a specified valve (V1, V2, or V3) based on predefined delta rules and comparison states between connected tanks, with clamping of negative values to zero.

## Possible Strategies
1. Identify the specified valve and its connected tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, EQUAL, LOW) based on the connected tanks' levels
3. Retrieve the predefined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **valve-delta-application**: Core logic for applying delta vectors and clamping negative values
- **state-prediction-tk02-h10**: Delta rules for V2 (B-C) in HIGH case [-1, 0, 0, 0]
- **state-prediction-tk02-h02**: Delta rules for V2 (B-C) in LOW case [-1, +1, 0, +1]

## Execution Checklist
1. Confirm valve is V2 (connected to B and C)
2. Verify comparison case is LOW (B < C)
3. Retrieve delta vector for V2 LOW: [-1, +1, 0, +1]
4. Apply delta to all tanks:
   - A: 1 + (-1) = 0
   - B: 1 + 1 = 2
   - C: 5 + 0 = 5
   - D: 4 + 1 = 5
5. Clamp any negative values (A becomes 0)

## Cautions
- Only applies to predefined comparison cases (HIGH, EQUAL, LOW)
- Requires access to valve-specific delta rule tables
- Assumes comparison states are precomputed and provided
- Clamping must be applied to all tanks after applying delta

Current observations and environment feedback always override this skill.