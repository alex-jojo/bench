# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve with a given comparison case using deterministic delta rules.

## Possible Strategies
1. Identify the valve (V2) and its connected tanks (B and C)
2. Compare the levels of B and C to confirm the HIGH case (B > C)
3. Retrieve the delta vector for V2 in HIGH case from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- Valve V2 in HIGH case (B > C) applies delta vector [+1, -1, +1, 0] to all four tanks
- The delta vector is applied simultaneously to all tanks in [A, B, C, D] order
- The comparison case is determined by the left tank (B) vs right tank (C) of the valve

## Execution Checklist
- Confirm valve identity is V2
- Verify B (9) > C (1) for HIGH case
- Apply delta vector [+1, -1, +1, 0] to all tanks
- Calculate new levels:
  - A: 7 + 1 = 8
  - B: 9 - 1 = 8
  - C: 1 + 1 = 2
  - D: 8 + 0 = 8
- Ensure all values are non-negative (no clamping needed)

## Cautions
- Assumes delta rules are available for V2 in HIGH case
- All changes are applied simultaneously to all tanks
- No evidence exists for other comparison cases for V2

Current observations and environment feedback always override this skill.