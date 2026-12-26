# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels after opening a valve (V1, V2, or V3) based on tank comparisons (HIGH/LOW/EQUAL) and predefined delta vectors, with non-negative clamping.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the predefined delta vector for the valve-case combination
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero

## Retrieved Lessons
- **valve-comparison-delta-application**: Provides the core logic for applying delta vectors and clamping results to non-negative values.
- **state-prediction-tk11-h14**: Demonstrates how to determine comparison cases and delegate delta application for V2.
- **state-prediction-tk11-h01**: Defines specific delta vectors for V2's LOW case as [0, -1, 0, +1], which affects B and D tanks.

## Execution Checklist
1. **Identify Valve**: Confirm the action is V2 (assigned to B and C).
2. **Determine Comparison Case**: Given "LOW" indicates B < C.
3. **Retrieve Delta Vector**: For V2's LOW case, use [0, -1, 0, +1] (from state-prediction-tk11-h11).
4. **Apply Delta Vector**: Add the delta to all four tanks:
   - A: 3 + 0 = 3
   - B: 3 + (-1) = 2
   - C: 6 + 0 = 6
   - D: 3 + 1 = 4
5. **Clamp Values**: All results are non-negative, so no clamping needed.

## Cautions
- Assumes predefined delta vectors are available for the specific valve-case combination.
- Does not handle unobserved cases (e.g., V2's EQUAL case).
- Relies on accurate delta rules for each valve/comparison case.
- All changes are applied simultaneously, not sequentially.

Current observations and environment feedback always override this skill.