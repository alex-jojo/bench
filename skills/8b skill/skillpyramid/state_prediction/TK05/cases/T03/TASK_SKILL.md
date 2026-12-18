# Valve Level Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the water levels in all four tanks after opening a specified valve, using comparison-based delta rules based on the initial state and valve action.

## Possible Strategies
1. Identify the target valve (V2) and its connected tanks (B and C)
2. Determine the comparison case (EQUAL) between B and C
3. Retrieve the delta vector for V2/EQUAL from the rule table
4. Apply the delta vector to all four tanks simultaneously
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve Delta Rules**: Use the standardized delta vectors from `valve-delta-rule-comparison-cases` for consistent calculations
- **Delta Application**: Always apply changes to all four tanks simultaneously
- **Clamping**: Ensure no tank level falls below zero after updates

## Execution Checklist
1. **Verify Valve**: Confirm action is V2 (connected to B and C)
2. **Check Comparison**: Confirm B and C levels are equal (5 and 5)
3. **Retrieve Delta**: Use delta vector [-1, 0, +1, -1] for V2/EQUAL
4. **Apply Changes**:
   - A: 9 + (-1) = 8
   - B: 5 + 0 = 5
   - C: 5 + 1 = 6
   - D: 7 + (-1) = 6
5. **Validate**: Ensure all levels are non-negative ([8, 5, 6, 6])

## Cautions
- Assumes the rule table contains the required delta vector for V2/EQUAL
- Clamps results to non-negative values as specified
- No other valves are active during this calculation

Current observations and environment feedback always override this skill.