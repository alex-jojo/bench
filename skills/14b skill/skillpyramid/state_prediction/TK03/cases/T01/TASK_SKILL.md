# Valve Action State Prediction for V2 EQUAL Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening valve V2 when connected tanks B and C are EQUAL.

## Possible Strategies
1. Identify valve V2's connected tanks (B and C)
2. Confirm comparison case is EQUAL (B = C)
3. Apply delta vector from retrieved rules: A-1, B-1, C-1, D-0
4. Clamp negative values to zero

## Retrieved Lessons
- From state-prediction-tk03-h02: When V2 acts on EQUAL B/C, A/B/C all decrease by 1
- From state-prediction-tk03-h07: Simultaneous updates must be applied to all tanks
- From valve-action-state-prediction: Delta vectors are applied to all four tanks

## Execution Checklist
1. Confirm valve is V2 and comparison is EQUAL (B = C)
2. Apply delta vector [-1, -1, -1, 0] to [A, B, C, D]
3. Clamp any negative values to zero
4. Return final state [A', B', C', D']

## Cautions
- Only applicable when B and C are exactly equal
- Delta vector is specific to V2 EQUAL case
- All tank updates must be applied simultaneously
- Negative levels are clamped to zero

Current observations and environment feedback always override this skill.