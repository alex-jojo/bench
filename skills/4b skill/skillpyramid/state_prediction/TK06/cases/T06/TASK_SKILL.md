# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on tank comparisons and fixed delta vectors.

## Possible Strategies
1. Identify the specified valve and its assigned tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the assigned tanks to determine the comparison case (LOW, EQUAL, or HIGH).
3. Retrieve the delta vector for the valve and comparison case from predefined rules.
4. Apply the delta vector to all four tanks simultaneously, clamping values to non-negative.

## Retrieved Lessons
- **Valve-Delta Rule Inference**: Maps tank comparisons to delta vectors for all valves.
- **State Prediction TK06-H15**: Confirms V1 LOW delta [-1, +1, 0, 0] but lacks explicit HIGH rules. Assumes symmetry for HIGH (opposite of LOW).
- **Valve-Delta Rule Abstraction**: Ensures delta vectors align with valve assignments and comparison cases.

## Execution Checklist
1. **Identify Valve**: Confirm the valve is V1 (assigned to A/B).
2. **Determine Comparison Case**: Compare A (10) and B (6) → HIGH (A > B).
3. **Retrieve Delta Vector**: 
   - For V1 HIGH, assume delta is [0, 0, 0, 0] (opposite of V1 LOW's [-1, +1, 0, 0]).
4. **Apply Delta Vector**:
   - new_A = max(0, 10 + 0) = 10
   - new_B = max(0, 6 + 0) = 6
   - new_C = max(0, 4 + 0) = 4
   - new_D = max(0, 10 + 0) = 10
5. **Clamp Values**: All values remain non-negative.

## Cautions
- Delta vectors must align with valve assignments and comparison cases.
- Assume symmetry for unobserved cases (e.g., V1 HIGH is opposite of V1 LOW).
- Verify rules against consistent examples; unresolved cases may require further data.