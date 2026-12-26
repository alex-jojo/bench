# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3), based on initial levels and tank comparison cases (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve and comparison case from rule tables
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- From `valve-action-rules-based-on-tank-comparison`: Delta vectors are valve-specific and must be retrieved based on the comparison case of the connected tanks.
- From `state-prediction-tk07-h06`: For V2 with EQUAL comparison (B=C), the delta vector is [-1, 0, 0, +1] (A-1, D+1).
- From `valve-action-prediction-framework`: Only the specified valve is active; changes are applied simultaneously to all tanks.

## Execution Checklist
1. Confirm the valve to open is V2
2. Verify the comparison case is EQUAL (B=4, C=4)
3. Apply delta vector [-1, 0, 0, +1] to tanks [A, B, C, D]
   - A: 2 + (-1) = 1
   - B: 4 + 0 = 4
   - C: 4 + 0 = 4
   - D: 4 + 1 = 5
4. Clamp any negative values to zero (not needed here)
5. Return final state [1, 4, 4, 5]

## Cautions
- Requires access to rule tables for delta vectors (not explicitly provided in this task)
- Assumes no cross-tank interactions beyond the specified valve
- Must explicitly handle negative clamping (e.g., if A were 0, it would remain 0)
- The rule for V2-EQUAL comes from trajectory H06 but may not be universally applicable

Current observations and environment feedback always override this skill.