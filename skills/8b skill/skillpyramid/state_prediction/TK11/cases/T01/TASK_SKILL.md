# Predict Tank Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V2 in this case) and its connected tanks (B and C)
2. Compare the levels of connected tanks (B and C) to determine the comparison case (LOW in this scenario)
3. Retrieve the fixed delta vector for V2 with LOW comparison case: [0, -1, 0, +1]
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- Valve V2 (B-C) with LOW comparison case uses delta vector [0, -1, 0, +1] (from valve-delta-rules)
- All four tanks must be updated simultaneously with the delta vector
- Negative values must be clamped to zero

## Execution Checklist
- Verify valve is V2 and comparison case is LOW
- Apply delta vector [0, -1, 0, +1] to all tanks
- Calculate new levels:
  - A: 3 + 0 = 3
  - B: 3 + (-1) = 2
  - C: 6 + 0 = 6
  - D: 3 + 1 = 4
- Confirm all values are non-negative

## Cautions
- Ensure delta vector matches valve and comparison case
- Apply updates to all four tanks simultaneously
- Clamp any negative values to zero
- Only V2 is active; other valves remain unchanged

Current observations and environment feedback always override this skill.