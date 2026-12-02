# Valve V3 Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening valve V3, applying fixed adjustment rules based on the comparison between tanks C and D.

## Possible Strategies
1. Confirm the comparison between tanks C and D is LOW (C < D)
2. Apply V3's fixed adjustments for LOW case (C increases by 1, D decreases by 1)
3. Clamp values to non-negative integers

## Retrieved Lessons
- **Valve V3 (C-D) LOW Adjustment**: When C < D, C increases by 1 and D decreases by 1 (observed in trajectory H14). 
- **Simultaneous Changes**: All adjustments occur at once, with no external factors affecting the logic.
- **Clamping Rule**: If any tank's level drops below zero, set it to zero.

## Execution Checklist
1. **Validate Comparison**: Confirm C (6) < D (7) for LOW comparison.
2. **Apply Adjustments**:
   - Tank C: 6 + 1 = 7
   - Tank D: 7 - 1 = 6
   - Tanks A and B remain unchanged.
3. **Clamp Values**: All values are non-negative, no clamping needed.

## Cautions
- Assumes fixed adjustment rules for V3's LOW case.
- Requires exact validation of the comparison result.
- No other valves are active during this operation.

Current observations and environment feedback always override this skill.