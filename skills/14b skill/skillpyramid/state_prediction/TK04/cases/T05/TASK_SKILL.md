# Valve Action Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for four-tank system after opening a single valve (V1, V2, or V3) based on tank comparison cases (HIGH, EQUAL, LOW)

## Possible Strategies
1. Identify valve and its assigned tank pair (V1=A-B, V2=B-C, V3=C-D)
2. Determine comparison case from initial levels (HIGH, EQUAL, LOW)
3. Apply predefined delta vector for valve-comparison case
4. Clamp negative values to zero

## Retrieved Lessons
- From valve-action-delta-rules-abstraction: 
  - Use delta vectors specific to valve-comparison case
  - Apply changes to all four tanks simultaneously
  - Clamp negative values to zero
- From state-prediction-tk04-h06: 
  - V1 in HIGH case has delta [+1, 0, -1, +1]
- From state-prediction-tk04-h07: 
  - Confirms V1 HIGH delta as [+1, 0, -1, +1]
  - Shows simultaneous application of deltas

## Execution Checklist
1. Confirm valve is V1 (assigned to A-B)
2. Verify comparison case is HIGH (A=9 > B=4)
3. Apply delta vector [+1, 0, -1, +1] to all tanks:
   - A: 9 + 1 = 10
   - B: 4 + 0 = 4
   - C: 0 + (-1) = 0 (clamped from -1)
   - D: 9 + 1 = 10
4. Ensure all values are non-negative

## Cautions
- Only applicable for V1 in HIGH case
- Delta vectors may vary for different valves/comparison cases
- Negative values must be explicitly clamped to zero
- No evidence for other comparison cases (EQUAL, LOW) for V1

Current observations and environment feedback always override this skill.