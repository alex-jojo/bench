# Valve Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between connected tanks and fixed adjustment rules.

## Possible Strategies
1. **Identify Valve and Tanks**: Determine which valve (V1, V2, or V3) is being opened and its connected tanks (V1: A-B, V2: B-C, V3: C-D).
2. **Determine Comparison**: Compare the levels of the connected tanks to classify the comparison as HIGH, EQUAL, or LOW.
3. **Apply Valve-Specific Rules**: Use the predefined adjustment rules for the valve type and comparison result.
4. **Simultaneous Adjustments**: Apply all changes at once, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Valve V3 (C-D)**: When the comparison is LOW (C < D), decrease tank D by 1. This rule is derived from the standardized tank-comparison-adjustment logic, which ensures consistent and predictable adjustments.

## Execution Checklist
- **Verify Comparison**: Confirm the comparison between tanks C and D is LOW (4 < 7).
- **Apply Rule for V3**: Decrease tank D by 1 (7 → 6).
- **Clamp Levels**: Ensure all tank levels remain non-negative. No clamping is needed here.
- **Output Result**: Final levels are [4, 6, 4, 6].

## Cautions
- **Assume Fixed Rules**: The adjustment rules for each valve and comparison state are fixed and must be applied strictly.
- **No External Factors**: Only the specified valve is active; other tanks remain unchanged.
- **Clamping to Zero**: If any tank's level drops below zero, it is set to zero. Not applicable in this case.

Current observations and environment feedback always override this skill.