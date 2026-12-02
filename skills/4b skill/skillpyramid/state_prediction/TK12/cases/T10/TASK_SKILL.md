# Valve Effect Prediction for V1 (EQUAL Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 when the comparison between tanks A and B is EQUAL.

## Possible Strategies
1. Evaluate the comparison between tanks A and B to determine the valve's effect.
2. Apply the fixed delta changes for V1 based on the comparison result.
3. Clamp any negative tank levels to zero.

## Retrieved Lessons
- **state-prediction-tk12-h16**: V1 reduces A by 1 when A = B, leaving B, C, and D unchanged.
- **valve-effects-based-on-tank-comparisons**: Valve effects are strictly determined by the comparison of its assigned tanks (A/B for V1).

## Execution Checklist
1. **Confirm Comparison**: Verify that tanks A and B are equal (A = B).
2. **Apply Delta Changes**:
   - Tank A: Decrease by 1.
   - Tanks B, C, D: Remain unchanged.
3. **Clamp Values**: Ensure all tank levels are non-negative (set to 0 if negative).

## Cautions
- Ensure the comparison is evaluated before applying valve effects.
- Verify tank-level clamping rules, especially if D would be reduced below 0 (though this case is not applicable here).
- This skill assumes the comparison is EQUAL; adjust logic if the comparison differs.

Current observations and environment feedback always override this skill.