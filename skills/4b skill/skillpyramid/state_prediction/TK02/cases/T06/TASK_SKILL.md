# Predict V2 Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening V2 based on the comparison between tanks B and C. Apply the valve's effect according to the comparison result (HIGH, EQUAL, or LOW).

## Possible Strategies
1. Compare the current levels of tanks B and C.
2. Apply V2's effect based on the comparison:
   - If B > C (HIGH): Decrease B by 1.
   - If B = C (EQUAL): Increase B by 1.
   - If B < C (LOW): Increase C by 1.
3. Apply all changes simultaneously to the affected tanks.
4. Clamp all tank levels to ≥0 if negative.

## Retrieved Lessons
- **V2 Effect (HIGH):** When B > C, B decreases by 1 (state-prediction-tk02-h14).
- **Generalized Valve Logic:** Valve effects depend on comparisons between assigned tanks (valve-comparison-pattern).
- **Clamping Rule:** If any tank level drops below zero, set it to zero (state-prediction-tk02-h14).

## Execution Checklist
1. **Compare B and C:** Check if B > C (HIGH), B = C (EQUAL), or B < C (LOW).
2. **Apply V2's Effect:**
   - If HIGH: B = B - 1.
   - If EQUAL: B = B + 1.
   - If LOW: C = C + 1.
3. **Update All Tanks:** Apply changes to A, B, C, D simultaneously.
4. **Clamp Values:** Set any tank level to 0 if it becomes negative.
5. **Output Final Levels:** Return the updated [A, B, C, D].

## Cautions
- Assumes the retrieved rule for V2 (B > C → B -1) is valid. If the environment differs, adjust the effect logic.
- No data exists for V2 effects in EQUAL or LOW comparisons (state-prediction-tk02-h14).
- Ensure all tank levels remain non-negative after applying changes.
- This skill is based on observed patterns and may not account for untested edge cases.