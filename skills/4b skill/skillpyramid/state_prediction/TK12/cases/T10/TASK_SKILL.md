# Valve Rule Application

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve (V1, V2, or V3) based on the comparison between its assigned tanks and a fixed delta vector.

## Possible Strategies
1. **Identify the valve** (e.g., V1 for tanks A and B).
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously, clamping negative values to zero.
5. **Validate the output** to ensure consistency with observed patterns.

## Retrieved Lessons
- **Valve Rule Abstract Pattern**: Ensures systematic application of valve-specific rules based on tank comparisons.
- **State Prediction H11**: Confirms that for V1 with EQUAL comparison (A = B), the delta vector is `[-1, +1, 0, 0]`.
- **State Prediction H16**: Validates that delta vectors are applied uniformly across all four tanks, even if the valve only affects two.

## Execution Checklist
1. **Identify the valve**: Confirm the specified valve (V1 in this case).
2. **Determine comparison case**: Compare the assigned tanks (A and B for V1). Since the initial levels are [3, 3, 4, 3], A = B → **EQUAL**.
3. **Retrieve delta vector**: For V1 and EQUAL comparison, the delta vector is `[-1, +1, 0, 0]`.
4. **Apply delta vector**:
   - A: 3 + (-1) = 2
   - B: 3 + 1 = 4
   - C: 4 + 0 = 4
   - D: 3 + 0 = 3
5. **Clamp negative values**: All results are non-negative, so no changes are needed.

## Cautions
- **Delta vector consistency**: Ensure the delta vector applies uniformly to all four tanks, even if the valve only affects two.
- **Comparison case accuracy**: Double-check the comparison between the valve's assigned tanks to avoid incorrect delta retrieval.
- **Environment feedback**: If the delta vector contradicts observed patterns, re-evaluate the comparison case or consult additional evidence.

Current observations and environment feedback always override this skill.