# Predict Valve V3 Effect Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, based on the comparison between tanks C and D.

## Possible Strategies
1. Identify the tanks affected by V3 (C and D).
2. Determine the comparison result (HIGH, EQUAL, LOW) between C and D.
3. Apply the fixed effect for V3 based on the comparison.
4. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons**: Valve V3's effect depends on the comparison between tanks C and D. For HIGH (C > D), C decreases by 1 and D increases by 1.
- **State Prediction TK10 H13**: For V3, HIGH (C > D) results in C -1 and D +1.
- **State Prediction TK10 H12**: V3's HIGH comparison (C > D) triggers C -1 and D +1.

## Execution Checklist
- **Current Tank Levels**: [7, 3, 7, 5]
- **Valve**: V3 (C and D)
- **Comparison**: HIGH (C > D)
- **Apply Effect**: C decreases by 1 → 7 - 1 = 6; D increases by 1 → 5 + 1 = 6
- **Clamp Negative Values**: All values remain non-negative.

## Cautions
- Ensure the comparison is between tanks C and D for V3.
- Verify the effect rules are applied to the correct tanks.
- Clamp negative values after changes, though this is not needed here.
- Use the provided comparison result (HIGH) to determine the effect.