# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3), based on the comparison case of the connected tanks and predefined delta vectors.

## Possible Strategies
1. Identify the valve to be opened (V1, V2, or V3)
2. Compare the assigned tanks for the valve:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Retrieve the corresponding delta vector from lower-level skills
5. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison**: Provides schema for determining delta vectors based on valve and comparison case
- **state-prediction-tk07-h06**: Demonstrates application of V3/EQUAL case with delta [0, +1, +1, 0]
- **valve-action-prediction-framework**: Defines procedural steps for delta vector retrieval and application

## Execution Checklist
1. Confirm the valve to be opened is V3
2. Verify the comparison case for C and D is EQUAL (C=8, D=8)
3. Retrieve delta vector for V3/EQUAL case from lower-level skills
   - Observed delta: [0, +1, +1, 0] (from state-prediction-tk07-h02)
4. Apply delta to all tanks:
   - A: 8 + 0 = 8
   - B: 7 + 1 = 8
   - C: 8 + 1 = 9
   - D: 8 + 0 = 8
5. Clamp any negative values to zero (not needed in this case)

## Cautions
- Assumes access to rule tables for delta vectors (not explicitly provided in this task)
- Does not account for untested comparison cases (e.g., V3 with HIGH or LOW)
- Requires accurate determination of comparison cases before applying deltas
- Delta vectors may vary between trajectories; use only tested cases

Current observations and environment feedback always override this skill.