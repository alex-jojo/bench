# Valve Effect Prediction for V3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3 once, based on the comparison between tanks C and D.

## Possible Strategies
1. Compare the levels of tanks C and D to determine the comparison result (HIGH, EQUAL, or LOW).
2. Apply the fixed effect of V3 based on the comparison result:
   - **HIGH (C > D):** Decrease C by 1, D remains unchanged.
   - **EQUAL (C = D):** Increase C by 1, D remains unchanged.
   - **LOW (C < D):** Increase C by 1, D remains unchanged.
3. Apply the changes simultaneously to all affected tanks.
4. Clamp any resulting tank level below zero to zero.

## Retrieved Lessons
- **valve-effects-comparison-pattern:** Valves' effects are determined by comparisons between their assigned tanks. V3 affects tanks C and D.
- **state-prediction-tk11-h06:** For V3 with HIGH comparison (C > D), the effect is to decrease C by 1.
- **state-prediction-tk11-h15:** V3's HIGH comparison (C > D) results in C decreasing by 1, with D unchanged.

## Execution Checklist
- **Compare C and D levels:** C = 10, D = 7 → HIGH.
- **Apply V3's effect:** Decrease C by 1 → C = 9, D remains 7.
- **Update all tanks:** A = 9, B = 0, C = 9, D = 7.
- **Validate:** Ensure no tank level is below zero.

## Cautions
- Only V3 is active; other valves have no effect.
- Comparison is strictly between tanks C and D, not the entire sequence.
- If the comparison result is unclear (e.g., due to edge cases), prioritize the most recent observed pattern.
- Tank levels cannot drop below zero, even if the effect suggests a negative change.