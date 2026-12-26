# Tank Valve Effect Prediction - V2 HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening valve V2 when the comparison between its connected tanks (B and C) is HIGH.

## Possible Strategies
1. **Determine Valve and Connection**: Identify V2 connects tanks B and C.
2. **Check Comparison**: Confirm B (9) > C (2) = HIGH.
3. **Apply Valve-Specific Rules**: Use rules from state-prediction-tk05-h18 for V2's HIGH case.
4. **Simultaneous Changes**: Adjust all tanks based on the comparison result.
5. **Clamp to Zero**: Ensure no tank level falls below zero.

## Retrieved Lessons
- **Valve V2 (B-C) HIGH**: Based on state-prediction-tk05-h18, when B > C, C increases by 1 while B remains unchanged. Other tanks (A and D) are unaffected.
- **Clamping**: If any tank's level drops below zero, set it to zero.

## Execution Checklist
- **Verify Connection**: Confirm V2 affects B and C.
- **Compare Levels**: B (9) > C (2) = HIGH.
- **Apply Rule**: C increases by 1 → C = 3.
- **Check Other Tanks**: A and D remain unchanged.
- **Clamp Levels**: All levels are non-negative.

## Cautions
- Assumes fixed adjustments for V2's HIGH case as per retrieved examples.
- No changes to A or D unless explicitly defined in rules.
- Ensure all changes occur simultaneously.

Current observations and environment feedback always override this skill.