# Valve Effect Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels after opening valve V2 based on the comparison between tanks B and C. Apply fixed rules for HIGH, EQUAL, and LOW states.

## Possible Strategies
1. Compare tanks B and C to determine the comparison result (HIGH, EQUAL, or LOW).
2. Apply V2's effect based on the comparison result:
   - If B > C (HIGH): B decreases by 1.
   - If B = C (EQUAL): B increases by 1.
   - If B < C (LOW): B increases by 1.
3. Update all four tanks with the effect.
4. Clamp negative values to zero.

## Retrieved Lessons
- **state-prediction-tk02-h14**: V2's effect for HIGH (B > C) is B decreases by 1. For other comparisons, the effect is not fully observed.
- **valve-comparison-pattern**: Generalized rule for V2: if B < C (LOW), B increases by 1.
- **state-prediction-tk02-h13**: V2's effect for HIGH (B > C) is B decreases by 1, but other comparisons are unverified.

## Execution Checklist
- Compare B and C levels to determine the comparison result.
- Apply V2's effect based on the comparison:
  - If HIGH (B > C): B decreases by 1.
  - If EQUAL (B = C): B increases by 1.
  - If LOW (B < C): B increases by 1.
- Update all four tanks with the effect.
- Clamp any negative values to zero.

## Cautions
- Ensure the comparison between B and C is correctly evaluated.
- Validate that the effect applies only to tanks B and C.
- Clamp negative values to zero after applying changes.
- Unresolved cases for non-HIGH comparisons may require further data.