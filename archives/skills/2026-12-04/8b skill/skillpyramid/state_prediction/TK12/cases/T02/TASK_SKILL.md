# Valve V3 Impact Prediction with HIGH Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank levels after opening valve V3 when the comparison between connected tanks (C and D) is HIGH.

## Possible Strategies
1. Identify the connected pair for V3 (C-D)
2. Verify the comparison state (HIGH: C > D)
3. Apply the fixed adjustment rule for HIGH comparison:
   - Decrease left tank (C) by 1
   - Leave right tank (D) unchanged
4. Clamp levels to ≥0 if necessary

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: For HIGH comparisons, the left tank decreases by 1
- **state-prediction-tk12-h15**: Valve operations affect only connected tanks with immediate adjustments
- **state-prediction-tk12-h04**: V3's effect is consistent with other valves when comparison rules apply

## Execution Checklist
- **Verify connection**: V3 connects C and D
- **Confirm comparison**: C (7) > D (3) → HIGH
- **Adjust left tank**: C = 7 - 1 = 6
- **Maintain right tank**: D remains 3
- **Validate levels**: [A=2, B=4, C=6, D=3] (all ≥0)

## Cautions
- Assumes consistent adjustment rules for HIGH comparisons
- No cascading effects beyond the C-D pair
- Levels are clamped to zero if negative (not needed here)

Current observations and environment feedback always override this skill.