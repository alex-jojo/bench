# Valve State Prediction for TK11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict final water levels [A', B', C', D'] after opening a single valve (V1, V2, or V3) based on predefined delta rules for specific comparison cases (HIGH/EQUAL/LOW).

## Possible Strategies
Apply valve-specific delta vectors based on pre-defined comparison cases (HIGH/EQUAL/LOW) and clamp negative values to zero. The delta vectors are determined by comparing the assigned tanks before opening the valve.

## Retrieved Lessons
- **valve-comparison-delta-application**: Provides core logic for applying delta vectors and clamping negative values to zero.
- **state-prediction-tk11-h14**: Demonstrates how to determine comparison cases and map them to delta vectors.
- **state-prediction-tk11-h01**: Confirms V1-HIGH case uses delta [0, +1, 0, 0] (only B increases by 1).

## Execution Checklist
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine case (HIGH, LOW, EQUAL)
3. Retrieve delta vector for valve-case combination:
   - V1-HIGH: [0, +1, 0, 0]
4. Apply delta vector to all four tanks simultaneously
5. Clamp any negative tank levels to zero (via `valve-comparison-delta-application` logic)

## Cautions
- Only supports observed cases from trajectory data (V1-HIGH is confirmed)
- Unobserved cases (V1-EQUAL/LOW, V2/3 cases) are not handled
- Assumes comparison cases are already determined from initial observation

Current observations and environment feedback always override this skill.