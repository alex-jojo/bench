# Valve Effect Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2, based on the comparison of tanks B and C before activation.

## Possible Strategies
1. **Evaluate the comparison** between tanks B and C to determine the relationship (HIGH, EQUAL, or LOW).
2. **Apply V2's fixed effect** based on the comparison result:
   - **EQUAL**: No change to tanks B and C.
   - **HIGH (B > C)**: B decreases by 1, C remains unchanged.
   - **LOW (B < C)**: C decreases by 1, B remains unchanged.
3. **Clamp values** to ensure non-negative results.

## Retrieved Lessons
- **valve-effects-based-on-tank-comparisons**: Valve effects are strictly determined by the comparison of its assigned tanks (B and C for V2).
- **state-prediction-tk12-h02**: For V2, EQUAL comparisons result in no changes to tanks B and C.
- **state-prediction-tk12-h16**: Valve effects are applied simultaneously to all tanks, with clamping to zero if negative.

## Execution Checklist
1. **Compare tanks B and C**: 
   - Current levels: B = 1, C = 1 → EQUAL.
2. **Apply V2's effect**:
   - Since B and C are EQUAL, no changes to B or C.
3. **Update all tanks**:
   - A remains 2, B remains 1, C remains 1, D remains 1.
4. **Verify non-negative values**: All levels are ≥ 0.

## Cautions
- Assumes fixed valve effects for comparison states; exact changes depend on unprovided valve configuration details.
- If the comparison were HIGH or LOW, changes to B or C would occur. For example:
  - HIGH (B > C): B decreases by 1, C remains unchanged.
  - LOW (B < C): C decreases by 1, B remains unchanged.
- Current observations and environment feedback always override this skill.