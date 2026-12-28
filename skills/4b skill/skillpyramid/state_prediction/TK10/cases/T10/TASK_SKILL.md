# Valve Delta Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening a specified valve based on a comparison case derived from the valve's assigned tanks.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Determine the active valve and its assigned tanks, then evaluate the comparison case (HIGH, EQUAL, or LOW) based on the before-state values of the assigned tanks.
2. **Retrieve Delta Vector**: Fetch the delta vector for the valve and comparison case from the applicable lower-level skill (e.g., state-prediction-tk10-h04).
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.

## Retrieved Lessons
- **Valve-Delta-Rule-Inference (state-prediction-tk10-h04)**: For V1 (A/B) with EQUAL comparison, the delta vector is [0, +1, 0, 0].
- **Valve-Delta-Rule-Inference-Framework**: Ensures consistent application of delta vectors across all tanks, even if only two are directly connected to the valve.
- **State-Prediction-Tk10-H04**: Confirms that for V1 in EQUAL case, the delta vector is [0, +1, 0, 0].

## Execution Checklist
- **Identify Valve**: Confirm the active valve is V1.
- **Determine Comparison Case**: Check A and B values (8 and 8) → EQUAL.
- **Retrieve Delta Vector**: Use [0, +1, 0, 0] from state-prediction-tk10-h04 for V1 EQUAL.
- **Apply Delta Vector**: 
  - A: 8 + 0 = 8
  - B: 8 + 1 = 9
  - C: 4 + 0 = 4
  - D: 4 + 0 = 4
- **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes rule table consistency and that the delta vector applies to all four tanks.
- May need adjustment for valve-specific rule variations not covered in the provided rules.
- Current observations and environment feedback always override this skill.