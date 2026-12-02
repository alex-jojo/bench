# Valve Effect Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening valve V1 based on the comparison between tanks A and B.

## Possible Strategies
1. Compare the levels of tanks A and B to determine the comparison result (HIGH, EQUAL, or LOW).
2. Apply the specific effect of V1 based on the comparison result:
   - **HIGH (A > B):** Decrease tank A by 1, leave B unchanged.
   - **EQUAL (A = B) or LOW (A < B):** Increase tank A by 1, leave B unchanged.
3. Update all four tanks' levels simultaneously, ensuring no tank drops below zero.

## Retrieved Lessons
- **Valve-comparison-pattern:** The effect of V1 depends on the comparison between A and B, with specific changes applied based on the result.
- **State-prediction-tk02-h14:** For V1, HIGH (A > B) causes A to decrease by 1. EQUAL/LOW (A = B or A < B) causes A to increase by 1.

## Execution Checklist
1. **Compare tanks A and B:** 
   - Given before levels [5, 2, 7, 9], A = 5, B = 2 → HIGH.
2. **Apply V1 effect:**
   - Since comparison is HIGH, decrease A by 1 → A = 4.
   - B remains unchanged (2).
   - C and D are unaffected (7 and 9).
3. **Clamp levels to ≥0:** All values are non-negative, so no adjustments needed.

## Cautions
- Only apply changes to tanks A and B when V1 is active.
- Ensure the comparison logic matches the valve's assigned tank pair (A and B).
- Verify that the comparison result (HIGH, EQUAL, or LOW) is correctly evaluated.
- No assumptions about unobserved comparison cases (e.g., V2 with EQUAL or LOW).
- Current observations and environment feedback always override this skill.