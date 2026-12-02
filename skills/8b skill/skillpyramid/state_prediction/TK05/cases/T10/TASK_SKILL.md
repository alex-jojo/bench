# Valve Effect Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between its connected tanks and fixed adjustment rules.

## Possible Strategies
1. **Identify Valve and Connection**: Determine which valve is being opened and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Compare Tanks**: Evaluate the comparison result (HIGH, EQUAL, LOW) between the connected tanks.
3. **Apply Valve-Specific Rules**: Use the fixed adjustment rules for the valve and comparison case.
4. **Simultaneous Changes**: Update all affected tanks' levels at once.
5. **Clamp to Zero**: Ensure no tank's level drops below zero.

## Retrieved Lessons
- **Valve V3 (C-D)**: When the comparison is HIGH (C > D), the rule is that **D decreases by 1** (C remains unchanged). This is derived from the observed pattern in `state-prediction-tk05-h18`.
- **Clamping**: If any tank's level becomes negative after adjustment, set it to zero.

## Execution Checklist
1. **Valve Identification**: Confirm the valve is V3, connected to tanks C and D.
2. **Comparison Check**: Verify that C (7) > D (4) matches the HIGH comparison.
3. **Apply Rule**: For V3 HIGH, decrease D by 1.
4. **Update Levels**: 
   - A remains 2.
   - B remains 4.
   - C remains 7.
   - D becomes 4 - 1 = 3.
5. **Clamp Check**: All levels are non-negative, so no clamping needed.

## Cautions
- **Rule Specificity**: The adjustment for V3 HIGH only affects D. Other tanks (A, B, C) remain unchanged.
- **Comparison Accuracy**: Ensure the comparison between C and D is correctly identified as HIGH.
- **No External Factors**: Only the specified valve's rules are applied; other valves remain inactive.

Current observations and environment feedback always override this skill.