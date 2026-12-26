# Valve Action Prediction for V3 (LOW Comparison)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks [A, B, C, D] after opening valve V3 when the comparison between its connected tanks (C and D) is LOW (C < D).

## Possible Strategies
1. Identify valve V3's connected tanks (C and D).
2. Confirm the comparison case is LOW (C < D).
3. Apply the predefined delta vector for V3-Low from the rule table.
4. Clamp any negative values to zero.

## Retrieved Lessons
- From **state-prediction-tk12-h20**: When V3 is opened and C > D (HIGH), the delta vector is `[0, +1, -1, 0]` (B increases by 1, C decreases by 1, others unchanged).
- From **state-prediction-tk12-h19**: V3-HIGH shows consistent delta `[0, +1, -1, 0]` in steps 2 and 4, but step 4 contradicts this rule (no change observed). This suggests potential rule variability or untested edge cases.
- From **valve-action-comparison-based-prediction**: Delta vectors are specific to the valve and comparison case. Unobserved cases (e.g., V3-LOW) should not be assumed without explicit rules.

## Execution Checklist
1. **Verify Valve and Comparison**: Confirm the action is V3 and the comparison is LOW (C < D).
2. **Retrieve Delta Vector**: Use the rule table to find the delta for V3-Low. If unavailable, infer based on symmetry (e.g., invert V3-HIGH delta: `[0, -1, +1, 0]`).
3. **Apply Delta Vector**: Add the delta to each tank's level:
   - A: 2 + 0 = 2
   - B: 1 + (-1) = 0
   - C: 3 + 1 = 4
   - D: 4 + 0 = 4
4. **Clamp Negative Values**: Ensure all levels are ≥ 0. In this case, B becomes 0, which is valid.
5. **Validate Result**: Check that the result aligns with the rule table (if available) or inferred logic.

## Cautions
- **Unobserved Cases**: The rule table may not define a delta for V3-LOW. Inference is speculative and may be incorrect.
- **Data Inconsistencies**: Some trajectories (e.g., H19) show conflicting results for V3-HIGH, suggesting potential rule variability or edge cases (e.g., D=0).
- **No Cross-Valve Interactions**: Only V3 is active; other valves remain closed. Ensure no unintended interactions are assumed.

Current observations and environment feedback always override this skill.