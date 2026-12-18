# Predict Water Levels After Valve Operation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on comparison cases between connected tanks.

## Possible Strategies
1. Identify the specified valve (V3) and its connected tanks (C and D)
2. Compare levels of connected tanks (C=7, D=3) to determine comparison_case=HIGH
3. Retrieve delta vector for V3 when comparison_case=HIGH: [0, +1, -1, 0]
4. Apply delta vector to all four tanks simultaneously
5. Clamp all tank levels to non-negative values

## Retrieved Lessons
- Valve V3 (C-D) with HIGH comparison case applies delta [0, +1, -1, 0] to all tanks
- Delta vectors are applied simultaneously to all four tanks
- Negative levels are clamped to zero

## Execution Checklist
- Verify valve is V3
- Confirm comparison_case is HIGH (C=7 > D=3)
- Apply delta vector [0, +1, -1, 0] to all tanks
- Calculate new levels: 
  - A: 2 + 0 = 2
  - B: 4 + 1 = 5
  - C: 7 - 1 = 6
  - D: 3 + 0 = 3
- Ensure all values are non-negative

## Cautions
- Ensure delta vector applies to all four tanks simultaneously
- Clamp results to zero if negative (not needed in this case)
- Verify comparison_case matches initial state

Current observations and environment feedback always override this skill.