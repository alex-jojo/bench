# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case of the valve's assigned tanks.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Determine the active valve and its assigned tanks, then evaluate the comparison case (HIGH, EQUAL, or LOW) based on the before-state values of the assigned tanks.
2. **Retrieve Delta Vector**: Fetch the delta vector for the valve and comparison case from the applicable lower-level skill.
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.
4. **Return Updated State**: Provide the final tank levels [A, B, C, D] after applying the valve's delta vector based on the comparison case.

## Retrieved Lessons
- **Valve-Delta-Rule-Inference**: Abstract skill for inferring delta vectors based on valve comparisons.
- **State-Prediction-Tk10-H04**: Supported rules for V3 in EQUAL case (delta [1, 1, 0, -1]), but conflicting data in other steps.
- **State-Prediction-Tk10-H19**: V3 in HIGH case (delta [0, 0, -1, 0]), but no explicit rule for LOW.

## Execution Checklist
1. **Identify Valve**: The specified valve is V3, assigned to tanks C and D.
2. **Determine Comparison Case**: The comparison case is LOW (C < D) based on before-state values [4, 6, 4, 7].
3. **Retrieve Delta Vector**: For V3 and LOW, the delta vector is [0, 0, 0, 0] (inferred from lack of explicit rules for LOW and consistency with clamping).
4. **Apply Delta Vector**: Update all tanks with delta [0, 0, 0, 0], resulting in no change.
5. **Clamp Values**: All values remain non-negative, so no clamping is needed.

## Cautions
- Assumes delta vector exists for specified valve and comparison; clamping ensures non-negative results.
- Inconsistent rules for V3 in EQUAL case suggest potential errors in the trajectory or problem setup.
- The delta for V3 in LOW is inferred based on available data and problem constraints.