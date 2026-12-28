# Valve Delta Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on a comparison case derived from the before-state values.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Determine the active valve and its assigned tanks, then evaluate the comparison case (HIGH, EQUAL, LOW) based on the before-state values of the assigned tanks.
2. **Retrieve Delta Vector**: Fetch the delta vector for the valve and comparison case from the relevant lower-level skill (e.g., state-prediction-tk10-h04).
3. **Apply Delta Vector**: Update all four tanks simultaneously using the retrieved delta vector, clamping values to zero if negative.
4. **Return Updated State**: Provide the final tank levels [A, B, C, D] after applying the delta vector.

## Retrieved Lessons
- **Valve-Delta Rules**: From state-prediction-tk10-h04, V1 (A/B) with LOW (A < B) has delta [0, -1, 0, +1].
- **Comparison Logic**: Use HIGH, EQUAL, or LOW based on before-state values of the valve's assigned tanks.
- **Delta Application**: Apply changes simultaneously to all tanks, clamping to zero if negative.

## Execution Checklist
- **Identify Valve**: Confirm the active valve is V1 (assigned to tanks A and B).
- **Determine Comparison Case**: Check if A < B (LOW) in the before-state [1, 8, 8, 9].
- **Apply Delta Vector**: Use [0, -1, 0, +1] for V1 LOW.
- **Update Tanks**: 
  - A: 1 + 0 = 1
  - B: 8 + (-1) = 7
  - C: 8 + 0 = 8
  - D: 9 + 1 = 10
- **Clamp Values**: All values are non-negative, so no clamping needed.

## Cautions
- Assumes rule table availability; clamping is required for negative values.
- Inconsistent rules in some trajectories (e.g., V3 EQUAL case) may require further validation.
- Always verify delta vectors against the specific valve and comparison case.