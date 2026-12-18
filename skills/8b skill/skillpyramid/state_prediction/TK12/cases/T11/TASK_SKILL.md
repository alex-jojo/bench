# Predict Valve Effect on Water Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the initial levels and a comparison case (HIGH, EQUAL, LOW) between connected tanks.

## Possible Strategies
1. Confirm the valve identity (V1, V2, or V3) and its connected tanks
2. Compare the levels of the connected tanks to determine the comparison_case
3. Retrieve the delta vector for the valve and comparison_case from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- For valve V3 (connected to C and D):
  - When comparison_case is HIGH (C > D), the delta vector is [0, +1, -1, 0]
  - This means:
    - Tank A remains unchanged (0)
    - Tank B increases by 1
    - Tank C decreases by 1
    - Tank D remains unchanged (0)

## Execution Checklist
- Verify the specified valve is V3
- Confirm the comparison_case is HIGH (C > D)
- Apply delta vector [0, +1, -1, 0] to initial levels [5, 4, 9, 1]
- Calculate new levels:
  - A: 5 + 0 = 5
  - B: 4 + 1 = 5
  - C: 9 - 1 = 8
  - D: 1 + 0 = 1
- Ensure all values are non-negative (no clamping needed)

## Cautions
- The delta vector assumes the comparison_case is correctly determined from the initial state
- The same delta vector is applied to all four tanks regardless of valve connection
- No trajectory anomalies have been observed for this specific case

Current observations and environment feedback always override this skill.