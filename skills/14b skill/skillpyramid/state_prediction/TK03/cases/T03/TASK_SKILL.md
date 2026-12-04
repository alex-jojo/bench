# Valve Adjustment Prediction for EQUAL State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks after opening a specified valve, based on the comparison state (HIGH/EQUAL/LOW) of its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the levels of the assigned tanks to determine the comparison state
3. Apply the pre-defined four-tank adjustment pattern for the valve and comparison state
4. Clamp any negative values to zero

## Retrieved Lessons
- From "valve-comparison-adjustment-pattern": The adjustment depends on the comparison state of the assigned tanks and is deterministic.
- From "state-prediction-tk03-h18": For V1 (A-B) in EQUAL state, the adjustment is [+1, -1, -1, 0] for tanks A, B, C, D respectively.
- From "state-prediction-tk03-h19": V1 adjustments when A=B (EQUAL) are not explicitly tested but patterns from similar scenarios suggest directional changes.

## Execution Checklist
1. Confirm the valve is V1 and the comparison state is EQUAL
2. Apply the adjustment pattern: A+1, B-1, C-1, D remains
3. Clamp any negative values to zero (not needed here)
4. Return the new levels [A+1, B-1, C-1, D]

## Cautions
- Adjustment patterns are task-specific and may not generalize across different valve configurations
- Only apply patterns for comparison states that have been explicitly observed
- If any tank level would drop below zero, clamp it to zero

Current observations and environment feedback always override this skill.