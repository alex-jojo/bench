# Tank Valve Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in all four tanks after opening a specified valve (V1, V2, or V3) based on pre-defined comparison-adjustment rules. 

## Possible Strategies
1. **Identify Valve and Connection**: Confirm V3 connects tanks C and D.
2. **Confirm Comparison**: Verify the comparison between C and D is LOW (C < D).
3. **Apply Valve-Specific Rules**: Use the rule for V3's LOW comparison (C < D) to adjust levels.
4. **Simultaneous Changes**: Update all affected tanks' levels at once.
5. **Clamp to Zero**: Ensure no tank's level drops below zero.

## Retrieved Lessons
- **Valve V3 (C-D) LOW Adjustment**: When C < D, C increases by 1 and D remains unchanged (from state-prediction-tk05-h18).
- **Clamping Rule**: If any tank's level drops below zero, set it to zero (from tank-comparison-adjustment).

## Execution Checklist
- **Valve Identification**: Confirm V3 operates on tanks C and D.
- **Comparison Check**: Ensure C (4) < D (5) for LOW comparison.
- **Apply Adjustment**: Increase C by 1 (from 4 to 5), D remains 5.
- **Final Validation**: Ensure all levels are non-negative.

## Cautions
- Assumes correct valve-tank mapping (V3 to C-D).
- Requires exact comparison type matching (LOW in this case).
- No external factors affect the adjustment logic.

Current observations and environment feedback always override this skill.