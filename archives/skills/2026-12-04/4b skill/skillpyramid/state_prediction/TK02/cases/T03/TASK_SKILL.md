# Valve Effect Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1, based on the comparison between tanks A and B. The prediction follows the established rules for V1's effect based on the comparison result.

## Possible Strategies
1. **Compare tanks A and B** to determine the comparison result (HIGH, EQUAL, or LOW).
2. **Apply V1's effect** based on the comparison:
   - If **EQUAL** (A = B): A increases by 1, B remains unchanged.
   - If **HIGH** (A > B): A decreases by 1, B remains unchanged.
   - If **LOW** (A < B): B increases by 1, A remains unchanged.
3. **Apply all changes simultaneously** to the affected tanks.
4. **Clamp tank levels to ≥0** if negative.

## Retrieved Lessons
- **state-prediction-tk02-h14**: For V1, when A = B (EQUAL), A increases by 1. This rule is consistent with the observed trajectory.
- **valve-comparison-pattern**: The effect of V1 depends on the comparison between A and B, with specific changes applied to the left tank (A) based on the comparison result.

## Execution Checklist
- **Compare A and B**: Check the current levels of tanks A and B. In this case, A = 6 and B = 6 → EQUAL.
- **Apply V1's effect**: Since the comparison is EQUAL, increase A by 1. B remains unchanged.
- **Adjust other tanks**: V1 only affects tanks A and B. Tanks C and D remain unchanged.
- **Clamp values**: All resulting levels are non-negative, so no clamping is needed.

## Cautions
- **Assumptions**: The comparison result (EQUAL) is accurate and follows the retrieved skill's logic. No concrete actions are needed as the task is purely predictive.
- **Unresolved Cases**: Other valves (V2, V3) have unverified rules for non-HIGH comparisons, but this skill focuses only on V1.
- **Environment Feedback**: Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.