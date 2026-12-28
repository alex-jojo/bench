# Valve Delta Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on pre-defined delta rules tied to tank pair comparisons.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its assigned tank pair.
2. Compare the left and right tanks of the valve's assigned pair to determine the comparison case (LOW, EQUAL, HIGH).
3. Retrieve the delta vector for the valve and comparison case from the rule table.
4. Apply the delta vector to all four tanks simultaneously, clamping any negative values to zero.
5. Output the updated tank levels.

## Retrieved Lessons
- **Valve-delta-rules-based-on-comparison-cases**: Framework for applying delta rules based on tank pair comparisons.
- **State-prediction-tk03-h15**: Specifies that for V3 (C-D) with HIGH (C > D), the delta vector is `[0, 0, -1, 0]`.
- **State-prediction-tk03-h11**: Confirms that delta rules apply to all four tanks, even if the valve affects only two.

## Execution Checklist
1. **Identify Valve**: Confirm the valve is V3 (assigned to tanks C and D).
2. **Determine Comparison Case**: Compare C (7) and D (3). Since 7 > 3, the comparison case is HIGH.
3. **Retrieve Delta Vector**: From state-prediction-tk03-h15, the delta for V3 HIGH is `[0, 0, -1, 0]`.
4. **Apply Delta**: Update all tanks:
   - A: 8 + 0 = 8
   - B: 7 + 0 = 7
   - C: 7 + (-1) = 6
   - D: 3 + 0 = 3
5. **Clamp Negative Values**: All values are non-negative, so no changes are needed.
6. **Output Result**: The new tank levels are [8, 7, 6, 3].

## Cautions
- Assumes the rule table exists and is consistent with the provided rules.
- Validates that the comparison case matches the valve's assigned tank pair.
- If the comparison case is untested (e.g., V3 HIGH), the delta vector may need further validation.
- Always prioritize the most specific rule (e.g., state-prediction-tk03-h15) over general rules.