# Valve Operation Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on predefined adjustment rules tied to tank comparisons.

## Possible Strategies
1. Identify the valve and its connected tanks (V1 connects A-B, V2 connects B-C, V3 connects C-D)
2. Compare the levels of the connected tanks to determine HIGH, EQUAL, or LOW
3. Apply the valve-specific adjustment rules based on the comparison result
4. Simultaneously update all affected tanks' levels
5. Clamp any negative values to zero

## Retrieved Lessons
- **Valve V1 (A-B) HIGH (A > B)**: A decreases by 1, B increases by 1 (confirmed by state-prediction-tk05-h18)
- **Simultaneous adjustments**: All changes occur at once (tank-comparison-adjustment)
- **Non-negative constraint**: Levels cannot drop below zero (tank-comparison-adjustment)

## Execution Checklist
1. **Valve Identification**: Confirm action is V1 (connected to A and B)
2. **Comparison Check**: Verify A (2) > B (1) = HIGH
3. **Apply Rule**: 
   - A = 2 - 1 = 1
   - B = 1 + 1 = 2
   - C and D remain unchanged (7 and 8)
4. **Clamp Values**: All values are non-negative
5. **Final Output**: [1, 2, 7, 8]

## Cautions
- Only V1's HIGH rule applies (other cases like EQUAL or LOW are not tested)
- No indirect effects on non-connected tanks (C and D remain unchanged)
- Assumes the fixed adjustment pattern from observed trajectories

Current observations and environment feedback always override this skill.