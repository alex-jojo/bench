# Valve Effect Prediction for V3 (LOW Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening V3 when the comparison between C and D is LOW, applying fixed four-tank changes based on the comparison state.

## Possible Strategies
1. Confirm the comparison state (LOW) between C and D.
2. Apply V3's fixed effect for LOW comparison: C decreases by 1, D increases by 1.
3. Ensure non-negative results for all tanks.

## Retrieved Lessons
- **V3 (C-D) with LOW (C < D):** C decreases by 1, D increases by 1 (state-prediction-tk08-h20).
- **Fixed four-tank changes:** Only C and D are modified when V3 is active (valve-effect-inference-abstract).
- **Numeric context:** Starting levels [6,7,6,7] with C=6 < D=7 (state-prediction-tk08-h15).

## Execution Checklist
1. **Confirm comparison:** Verify C (6) < D (7) → LOW.
2. **Apply V3 effect:** 
   - C = 6 - 1 = 5
   - D = 7 + 1 = 8
3. **Clamp negative values:** All tanks remain non-negative.
4. **Output final levels:** [A=6, B=7, C=5, D=8].

## Cautions
- Ensure comparison is strictly between C and D (not other tanks).
- Avoid cross-valve interference; only V3 is active.
- If negative values arise, clamp to zero (though not needed here).
- Unobserved comparison states (e.g., EQUAL/HIGH for V3) require further evidence.