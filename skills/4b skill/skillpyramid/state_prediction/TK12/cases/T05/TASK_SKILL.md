# Valve Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after activating a single valve based on the comparison between its assigned tanks.

## Possible Strategies
1. **Identify the Valve**: Extract the valve from the action parameter (e.g., "V3").
2. **Determine Comparison Case**: Compare the left and right tanks of the valve's assigned pair (e.g., C and D for V3).
3. **Retrieve Delta Vector**: Use the valve's rule table to find the delta vector for the comparison case (e.g., EQUAL for V3).
4. **Apply Delta**: Update all four tanks using the delta vector, clamping values to zero if negative.
5. **Validate Output**: Ensure the result matches expected patterns from retrieved skills.

## Retrieved Lessons
- **Valve Rule Abstract Pattern**: Framework for applying rules based on tank comparisons.
- **State-Prediction-Tk12-H11**: Confirms V3's EQUAL case delta as `[0, 0, +1, 0]`.
- **State-Prediction-Tk12-H18**: Validates V3's EQUAL case delta as `[0, 0, +1, 0]`.

## Execution Checklist
1. **Identify Valve**: Confirm action is "V3".
2. **Compare Tanks**: For V3, compare C (5) and D (5) → EQUAL.
3. **Apply Delta**: Use delta `[0, 0, +1, 0]` from V3's EQUAL case.
4. **Update Tanks**:
   - A: `5 + 0 = 5`
   - B: `4 + 0 = 4`
   - C: `5 + 1 = 6`
   - D: `5 + 0 = 5`
5. **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Ensure the delta vector matches the valve's assigned tanks and comparison case.
- Verify that the delta applies to all four tanks, even if the valve only affects two.
- Resolve contradictions in retrieved skills by prioritizing trajectory-specific evidence (e.g., H11, H18).

Current observations and environment feedback always override this skill.