# Valve State Prediction for V1 EQUAL

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of all four tanks [A, B, C, D] after opening valve V1, given the initial levels and a comparison state of EQUAL between connected tanks A and B.

## Possible Strategies
1. Use valve-comparison-logic to confirm the EQUAL state between A and B
2. Apply the V1 EQUAL rule: Increase A by 1, decrease B by 1
3. Leave C and D unchanged (no effect from V1)
4. Clamp any negative values to 0

## Retrieved Lessons
- valve-comparison-logic confirms the EQUAL state between A and B
- state-prediction-tk08-h15 defines V1 EQUAL rule as A+1, B-1
- state-prediction-tk08-h01 includes C-1 in V1 EQUAL but this appears to be an inconsistent outlier
- All changes must be applied simultaneously and levels cannot be negative

## Execution Checklist
1. Confirm comparison state is EQUAL between A and B using valve-comparison-logic
2. Apply the V1 EQUAL rule:
   - A = A + 1
   - B = B - 1
   - C = C (no change)
   - D = D (no change)
3. Clamp any negative values to 0
4. Return the new [A, B, C, D] levels

## Cautions
- Only applies to V1 with EQUAL comparison state
- Does not account for unobserved scenarios (e.g., V1 HIGH or LOW)
- Does not modify C or D for V1 actions
- Requires validation that the EQUAL state was correctly determined

Current observations and environment feedback always override this skill.