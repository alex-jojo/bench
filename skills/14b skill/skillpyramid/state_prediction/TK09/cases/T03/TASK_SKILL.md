# Valve Action Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for water level changes after opening a specific valve (V1, V2, or V3) based on comparison cases (HIGH, EQUAL, LOW) between assigned tanks.

## Possible Strategies
1. Identify the valve and its assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the relevant tanks to determine the comparison case (HIGH, EQUAL, LOW)
3. Apply the delta vector specific to the valve and comparison case
4. Clamp any negative values to zero

## Retrieved Lessons
- From **state-prediction-tk09-h18**: V2 in LOW (B < C) increases D by 1 (`[0, 0, 0, +1]`)
- From **state-prediction-tk09-h08**: V2 in LOW (B < C) increases D by 1
- From **state-prediction-tk09-h09**: V2 in LOW (B < C) increases D by 1

## Execution Checklist
1. Confirm the valve action (V2 in this case)
2. Compare B and C to determine the comparison case (LOW: B < C)
3. Apply delta vector `[0, 0, 0, +1]` to the before state `[1, 3, 5, 8]`
4. Calculate next state: `[1, 3, 5, 9]`
5. Clamp any negative values to zero (not needed here)

## Cautions
- Rules are based on observed trajectories and may not cover all edge cases
- Assumes no floating-point values and clamps negative results to zero
- Requires accurate identification of the comparison case

Current observations and environment feedback always override this skill.