# Valve Effect Prediction for V1 Based on A-B Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 when the comparison between tanks A and B is HIGH.

## Possible Strategies
1. **Evaluate the A-B comparison**: Confirm the comparison result (HIGH, EQUAL, or LOW) based on the current tank levels.
2. **Apply V1's fixed effect for HIGH**: Use the predefined delta changes for V1 when A > B.
3. **Clamp negative values**: Ensure all tank levels are non-negative after applying the changes.

## Retrieved Lessons
- **"state-prediction-tk12-h16"**: V1's HIGH effect is A-1, B-0, C+1, D-1.
- **"valve-effects-based-on-tank-comparisons"**: Valve effects are strictly determined by the comparison of its assigned tanks, with fixed delta changes applied based on the comparison result.

## Execution Checklist
1. **Compare A and B**: Check if A > B (HIGH). For the input [3, 1, 7, 0], A=3, B=1 → HIGH.
2. **Apply delta changes**:
   - A: 3 - 1 = 2
   - B: 1 (unchanged)
   - C: 7 + 1 = 8
   - D: 0 - 1 = -1 → clamped to 0.
3. **Validate non-negative levels**: All tanks are non-negative after clamping.

## Cautions
- The rules are derived from observed trajectories and may not cover all edge cases (e.g., D=0 in HIGH case).
- Always prioritize clamping negative values to zero after applying delta changes.
- This skill assumes the comparison is based on raw tank values before any valve effects.