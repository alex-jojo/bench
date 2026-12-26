# Valve Effect Prediction for V1 with LOW A-B Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 when the comparison between tanks A and B is LOW (A < B). The effect is determined by fixed delta changes applied simultaneously to all tanks.

## Possible Strategies
1. **Evaluate the A-B comparison** to confirm it is LOW (A < B).
2. **Apply the fixed delta changes** for V1 with LOW comparison: A decreases by 1, B remains unchanged, C increases by 1, D remains unchanged.
3. **Clamp all tank levels to zero** if any result is negative.

## Retrieved Lessons
- **state-prediction-tk12-h16**: Confirms that for V1 with LOW comparison, A-1, B stays, C+1, D stays.
- **valve-effects-based-on-tank-comparisons**: Abstracts the rule that valve effects are strictly determined by the comparison of its assigned tanks (A/B for V1).

## Execution Checklist
1. **Check the current A and B values** to confirm the comparison is LOW (A < B).
2. **Apply the delta changes**:
   - A = max(A - 1, 0)
   - B = B
   - C = C + 1
   - D = D
3. **Verify all tank levels are non-negative** after applying the changes.

## Cautions
- Ensure the comparison is evaluated before applying delta changes.
- Clamp values to zero if any tank level would become negative.
- This skill assumes the comparison is LOW; if the comparison differs, a different skill (e.g., `valve-effect-prediction-v1-high`) should be used.
- The delta rules are derived from observed trajectories but may not cover all edge cases (e.g., D = 0 in LOW case).