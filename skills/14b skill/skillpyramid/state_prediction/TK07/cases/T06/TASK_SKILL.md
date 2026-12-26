# Valve Action Prediction Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening a specific valve (V1, V2, or V3) based on the initial state and tank comparison cases.

## Possible Strategies
1. Identify the valve to be opened (V1, V2, or V3)
2. Compare the assigned tanks for the valve:
   - V1: Compare A and B (HIGH, EQUAL, LOW)
   - V2: Compare B and C (HIGH, EQUAL, LOW)
   - V3: Compare C and D (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve and comparison case from lower-level skills
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison**: Provides schema for delta vectors based on valve and comparison cases
- **valve-action-prediction-schema**: High-level procedural logic for predicting tank level changes
- **state-prediction-tk07-h04**: Confirms for V2 (B-C) LOW case, delta = [-1, +1, -1, 0]

## Execution Checklist
1. Confirm the valve to open is V2
2. Verify the comparison case is LOW (B < C) for tanks B=3 and C=6
3. Retrieve delta vector for V2 LOW from state-prediction-tk07-h04: [-1, +1, -1, 0]
4. Apply delta to initial levels [4, 3, 6, 4]:
   - A: 4 + (-1) = 3
   - B: 3 + 1 = 4
   - C: 6 + (-1) = 5
   - D: 4 + 0 = 4
5. Clamp all values to ≥0 (no clamping needed in this case)

## Cautions
- Requires access to rule tables mapping valves/comparison cases to delta vectors
- Assumes no negative levels after clamping
- Some comparison cases (e.g., EQUAL) may have untested delta rules
- Different trajectories may show varying delta patterns for the same valve/comparison case

Current observations and environment feedback always override this skill.