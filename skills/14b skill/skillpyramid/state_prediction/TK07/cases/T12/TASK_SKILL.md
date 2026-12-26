# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening a specific valve (V1, V2, or V3), based on the comparison case of the connected tanks.

## Possible Strategies
1. Identify the valve to open (V3 in this case).
2. Compare the assigned tanks for the valve (C and D for V3).
3. Determine the comparison case (EQUAL for C=7 and D=7).
4. Retrieve the delta vector from lower-level skills (e.g., [0, +1, +1, 0] from state-prediction-tk07-h02 for V3 EQUAL).
5. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparison**: Defines the procedural framework for identifying delta vectors based on valve type and comparison case.
- **state-prediction-tk07-h02**: Provides a rule for V3 with EQUAL comparison case: `[0, +1, +1, 0]` (B and C increase by 1).
- **valve-action-prediction-framework**: Outlines the workflow for applying delta vectors and clamping values to zero.

## Execution Checklist
1. Confirm the valve to open (V3) and its assigned tanks (C and D).
2. Check the initial levels: [A=9, B=5, C=7, D=7].
3. Determine the comparison case for V3 (C and D are EQUAL).
4. Retrieve the delta vector for V3 EQUAL from applicable lower-level skills (e.g., [0, +1, +1, 0]).
5. Apply the delta vector to all tanks:
   - A: 9 + 0 = 9
   - B: 5 + 1 = 6
   - C: 7 + 1 = 8
   - D: 7 + 0 = 7
6. Clamp any negative values to zero (not needed here).

## Cautions
- Delta vectors are valve-specific and depend on the comparison case (HIGH, EQUAL, LOW).
- The provided rules may not cover all possible scenarios (e.g., untested cases for V3 EQUAL in some skills).
- Always verify that the delta vector matches the observed comparison case and valve type.
- Negative tank levels are clamped to zero after applying changes.

Current observations and environment feedback always override this skill.