# Valve Delta Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case between its assigned tanks.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3) and its assigned tanks.
2. Compare the levels of the assigned tanks to determine the comparison case (LOW, EQUAL, or HIGH).
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **valve-delta-rule-inference-framework**: Provides the workflow for mapping comparisons to delta vectors.
- **state-prediction-tk06-h05**: Confirms that for V2 (B/C) in LOW case, the delta vector is [1, 0, -1, -1].
- **valve-delta-rule-inference**: Ensures delta vectors align with valve assignments and comparison cases.

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve is V2 (assigned to tanks B and C).
2. **Determine Comparison Case**: Compare B (2) and C (4). Since B < C, the comparison case is LOW.
3. **Retrieve Delta Vector**: For V2 in LOW case, the delta vector is [1, 0, -1, -1].
4. **Apply Delta Vector**:
   - A: 5 + 1 = 6
   - B: 2 + 0 = 2
   - C: 4 + (-1) = 3
   - D: 0 + (-1) = -1 → clamped to 0.
5. **Clamp Negative Values**: Ensure all tank levels are nonnegative.

## Cautions
- Ensure the delta vector is correctly retrieved for the specified valve and comparison case.
- Clamp negative values to zero after applying the delta.
- Verify that the delta vector aligns with the valve's assigned tanks and the observed comparison case.
- Use the rule table provided in the environment for accurate delta retrieval.