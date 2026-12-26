# Valve-Driven Tank Adjustment for V3 with LOW Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, and D after opening valve V3, given the initial levels and a comparison result of LOW between tanks C and D.

## Possible Strategies
1. **Identify connected tanks**: Valve V3 connects tanks C and D.
2. **Confirm comparison state**: The comparison between C and D is LOW (C < D).
3. **Apply adjustment rules**: For V3, when comparison is LOW, the left tank (C) increases by 1, while the right tank (D) remains unchanged.
4. **Clamp values**: Ensure all levels are non-negative (no clamping needed in this case).

## Retrieved Lessons
- **Valve-comparison-adjustment-pattern**: Adjustments are based on comparison outcomes. For LOW, the left tank increases.
- **State-prediction-tk02-h19**: Opening V3 increases the left tank (C) by 1 regardless of comparison.
- **State-prediction-tk02-h06**: For V3's LOW comparison, the left tank (C) increases by 1.

## Execution Checklist
- **Initial levels**: [9, 6, 7, 9]
- **Valve action**: V3 (connected to C and D)
- **Comparison**: LOW (C < D)
- **Adjustment**: Increase C by 1, D remains unchanged
- **Final levels**: [9, 6, 8, 9]

## Cautions
- Assumes fixed adjustment rules for V3 when comparison is LOW.
- Requires exact verification of the comparison state (C < D) before applying adjustments.
- No other valves are active, so only C and D are affected.