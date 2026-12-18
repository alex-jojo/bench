# Predict Valve Impact on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve with a given comparison case between connected tanks.

## Possible Strategies
1. Confirm the valve identity (V1/V2/V3) and its tank connections
2. Compare the levels of connected tanks to validate the provided comparison case (HIGH/EQUAL/LOW)
3. Retrieve the predefined delta vector for the valve and comparison case
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- For valve V3 (connected to C and D), a LOW comparison case (C < D) uses the delta vector [0, 0, 0, +1]
- The delta vector affects all four tanks simultaneously, even if the valve only connects two tanks
- Negative values must be clamped to zero after applying deltas

## Execution Checklist
- Verify the comparison case matches the initial state: C=3, D=4 → LOW (3 < 4)
- Apply delta vector [0, 0, 0, +1] to all tanks:
  - A: 2 + 0 = 2
  - B: 1 + 0 = 1
  - C: 3 + 0 = 3
  - D: 4 + 1 = 5
- Confirm all values are non-negative (no clamping needed)

## Cautions
- Ensure the delta vector is applied to all four tanks, not just the connected ones
- Verify the comparison case is calculated from the original before state
- The delta vector for V3 LOW is hypothesized and may vary in different trajectories

Current observations and environment feedback always override this skill.