# Predict Water Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison case between connected tanks.

## Possible Strategies
1. Confirm the valve identity (V3 connects tanks C and D)
2. Verify the comparison case (EQUAL between C=5 and D=5)
3. Retrieve the delta vector for V3/EQUAL from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- The delta vector for V3/EQUAL is [0, 0, +1, 0] based on the rule table
- All four tanks must be updated simultaneously with the same delta vector
- Negative values must be clamped to zero after all updates

## Execution Checklist
- Verify the comparison case between C and D is EQUAL (5 vs 5)
- Apply delta vector [0, 0, +1, 0] to all tanks:
  - A: 5 + 0 = 5
  - B: 4 + 0 = 4
  - C: 5 + 1 = 6
  - D: 5 + 0 = 5
- Confirm no negative values require clamping

## Cautions
- Ensure the delta vector applies to all four tanks, not just connected ones
- Verify the comparison case matches the initial state
- Check for any trajectory anomalies that might affect delta application

Current observations and environment feedback always override this skill.