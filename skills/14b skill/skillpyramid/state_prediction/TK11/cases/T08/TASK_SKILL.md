# Valve Action Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on predefined delta vectors for each valve-comparison case combination.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Use the provided comparison case (EQUAL in this task) to select the appropriate delta vector
3. Apply the delta vector to all four tanks simultaneously
4. Clamp any negative tank levels to zero

## Retrieved Lessons
- valve-comparison-delta-application: Provides core logic for delta vector application and clamping
- state-prediction-tk11-h01: Shows proper application of delta vectors to all four tanks, including the V1-EQUAL case Δ = [-1, +1, 0, 0]
- state-prediction-tk11-h14: Demonstrates handling of comparison cases and valve-specific effects

## Execution Checklist
1. Confirm the valve assignment (V1 connects A-B, comparison case is EQUAL)
2. Retrieve the delta vector for V1-EQUAL case: [-1, +1, 0, 0]
3. Apply delta to all four tanks:
   - A: 9 + (-1) = 8
   - B: 9 + (+1) = 10
   - C: 6 + 0 = 6
   - D: 4 + 0 = 4
4. Clamp any negative values to zero (not needed in this case)
5. Return final levels [8, 10, 6, 4]

## Cautions
- Requires access to the rule table mapping valve+case combinations to delta vectors
- Assumes nonnegative clamping is enforced after delta application
- Only applicable when comparison cases are already determined (as in this task)
- Does not handle unobserved valve-comparison cases

Current observations and environment feedback always override this skill.