# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) based on pre-action comparisons between connected tanks and fixed adjustment rules.

## Possible Strategies
1. **Verify Comparison**: Confirm the comparison type (HIGH/EQUAL/LOW) between the two tanks connected by the valve.
2. **Apply Valve Rules**: Use the valve-specific adjustment rules for the comparison type.
3. **Simultaneous Changes**: Apply all adjustments at once, ensuring no negative levels.

## Retrieved Lessons
- **tank-comparison-adjustment**: Standardized comparison rules for V1, V2, V3.
- **state-prediction-tk10-h17**: Valve-specific adjustments for V1 (A-B) when comparison is LOW.
- **state-prediction-tk10-h06**: Trigger adjustment logic for valve effects without reimplementing comparison rules.

## Execution Checklist
- **Input Validation**: Ensure current levels are in [A, B, C, D] order and the valve is V1, V2, or V3.
- **Comparison Check**: For V1, compare A and B. For V2, compare B and C. For V3, compare C and D.
- **Adjustment Application**: 
  - **V1 (A-B)**: 
    - **LOW (A < B)**: Decrease B by 1.
  - **V2 (B-C)**: 
    - **LOW (B < C)**: Decrease C by 1.
  - **V3 (C-D)**: 
    - **LOW (C < D)**: Decrease D by 1.
- **Clamping**: Set any negative levels to zero.

## Cautions
- Ensure the comparison interpretation matches the valve's connected tanks.
- Verify simultaneous changes for all connected tanks.
- No local implementation of comparison logic or adjustment rules.

Current observations and environment feedback always override this skill.