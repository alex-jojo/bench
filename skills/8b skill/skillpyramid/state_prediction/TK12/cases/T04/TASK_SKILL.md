# Predict Water Levels After Valve Open

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) with a given comparison case between connected tanks.

## Possible Strategies
1. Confirm the valve identity (V1/V2/V3) and its connected tanks
2. Compare the levels of connected tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector from the valve's rule table for the identified comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- For V1 (A-B): 
  - LOW (A < B): [-1, 0, 0, 0]
  - EQUAL (A = B): [-1, 0, 0, 0]
  - HIGH (A > B): [-1, 0, +1, -1]
- For V2 (B-C): 
  - HIGH (B > C): [1, -1, 0, -1]
  - EQUAL (B = C): [0, 0, 0, 0]
  - LOW (B < C): [0, 0, +1, -1]
- For V3 (C-D): 
  - HIGH (C > D): [0, +1, -1, 0]
  - EQUAL (C = D): [0, 0, +1, 0]
  - LOW (C < D): [0, 0, 0, +1]

## Execution Checklist
1. Verify the specified valve is V1, V2, or V3
2. Compare connected tanks:
   - For V1: Check if A < B (LOW), A = B (EQUAL), or A > B (HIGH)
   - For V2: Check if B < C (LOW), B = C (EQUAL), or B > C (HIGH)
   - For V3: Check if C < D (LOW), C = D (EQUAL), or C > D (HIGH)
3. Retrieve the corresponding delta vector from the valve's rule table
4. Apply the delta vector to all four tanks:
   - next_state[i] = max(0, before[i] + delta[i])
5. Confirm all values are non-negative

## Cautions
- Ensure the comparison case matches the initial state
- Apply deltas to all four tanks simultaneously
- Clamp negative values to zero
- Verify delta vectors align with observed examples in trajectories
- Be aware of potential data inconsistencies in trajectory anomalies

Current observations and environment feedback always override this skill.