# Valve State Prediction for TK12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on comparison between its assigned tanks and fixed delta vectors.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is specified (V1, V2, or V3).
2. **Determine Comparison Case**: Compare the left and right tanks of the active valve.
3. **Retrieve Delta Vector**: Use the rule table to get the delta vector for the valve and comparison case.
4. **Apply Delta**: Apply the delta to all four tanks simultaneously, clamping negative values to zero.
5. **Validate Output**: Ensure all tank levels are non-negative and consistent with the valve's assigned tanks.

## Retrieved Lessons
- **valve-rule-abstract-pattern**: Systematically apply valve-specific rules triggered by tank comparisons to predict state transitions.
- **state-prediction-tk12-h18**: For V2 (B-C) in HIGH (B > C), the delta vector is [0, -1, 0, -1].

## Execution Checklist
- **Identify Valve**: The specified valve is V2.
- **Determine Comparison Case**: B (9) > C (3) → HIGH.
- **Retrieve Delta Vector**: From state-prediction-tk12-h18, delta for V2 HIGH is [0, -1, 0, -1].
- **Apply Delta**:
  - A: 8 + 0 = 8
  - B: 9 + (-1) = 8
  - C: 3 + 0 = 3
  - D: 4 + (-1) = 3
- **Validate Output**: All values are non-negative.

## Cautions
- Requires accurate mapping of comparison cases to delta vectors.
- Assumes rule table consistency across instances.
- Conflicting delta vectors in retrieved skills may indicate incomplete or inconsistent data.
- Always verify delta application against the valve's assigned tanks.