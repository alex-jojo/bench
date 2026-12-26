# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes when opening valves V1, V2, or V3, based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve and its connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare connected tanks to determine comparison case (HIGH, EQUAL, LOW)
3. Apply valve-specific delta vector for the identified comparison case
4. Clamp any negative values to zero after applying deltas

## Retrieved Lessons
- From **valve-action-rule-application**: Delta vectors must be applied to all four tanks simultaneously, with explicit rules for each valve-comparison case.
- From **state-prediction-tk12-h16**: For V1-EQUAL, the delta vector is `[-1, 0, 0, 0]` (A decreases by 1, others unchanged).
- From **valve-action-comparison-based-prediction**: Only the specified valve opens, and changes are determined solely by the comparison state of its connected tanks.

## Execution Checklist
1. Confirm the specified valve is V1 (connected to A and B)
2. Verify the comparison case is EQUAL (A = B, both are 1)
3. Apply delta vector `[-1, 0, 0, 0]` to tanks [A, B, C, D]
   - A: 1 + (-1) = 0 (clamp to 0)
   - B: 1 + 0 = 1
   - C: 8 + 0 = 8
   - D: 6 + 0 = 6
4. Ensure no tank levels fall below zero (A is clamped to 0)

## Cautions
- Only V1 is active; other valves remain closed.
- Delta vectors are specific to each valve-comparison case and must not be assumed across valves.
- Negative levels are clamped to zero, overriding any delta that would produce them.

Current observations and environment feedback always override this skill.