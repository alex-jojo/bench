# Valve Action Prediction for Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specific valve, based on pre-defined delta vectors for each valve-comparison case combination.

## Possible Strategies
1. Identify the valve (V1, V2, V3) and its associated tank pair (V1: A-B, V2: B-C, V3: C-D)
2. Determine the comparison case (HIGH, LOW, EQUAL) between the associated tanks
3. Retrieve the pre-defined delta vector for the valve-comparison case
4. Apply the delta vector to the initial state, clamping values to non-negative integers

## Retrieved Lessons
- Valve action effects depend on comparison case (state-prediction-tk09-h13)
- Delta vectors are fixed per valve/comparison case (state-prediction-tk09-h18)
- Requires simultaneous application of delta vector (state-prediction-tk09-h04)

## Execution Checklist
1. Identify valve V2 (associated with tanks B and C)
2. Confirm comparison case is LOW (B < C) from initial state [5, 2, 4, 5]
3. Retrieve delta vector for V2-LOW case: [0, 0, 0, +1] (from state-prediction-tk09-h18)
4. Apply delta to initial state:
   - A: 5 + 0 = 5
   - B: 2 + 0 = 2
   - C: 4 + 0 = 4
   - D: 5 + 1 = 6
5. Clamp all values to ≥ 0 (already satisfied)

## Cautions
- Requires access to valve-specific delta rules (not all cases are covered in retrieved skills)
- Assumes no floating point operations (all changes are integer-based)
- Depends on accurate comparison case identification (LOW in this case)
- No evidence for EQUAL cases (may require different handling)

Current observations and environment feedback always override this skill.