# Valve Delta Prediction for TK06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on tank comparisons and predefined delta vectors.

## Possible Strategies
1. Identify the valve from the action parameter (V2 in this case).
2. Compare the assigned tanks (B and C for V2) to determine the comparison case (EQUAL here).
3. Retrieve the delta vector for the valve and comparison case from the rules.
4. Apply the delta vector to all four tanks simultaneously.
5. Clamp negative values to zero.

## Retrieved Lessons
- **Valve-delta-rule-inference**: Delta vectors are determined by comparing assigned tanks (B/C for V2) and applying predefined rules.
- **Valve-delta-rule-inference-framework**: Delta vectors are applied to all tanks simultaneously, with zero-boundary constraints.

## Execution Checklist
1. **Identify valve**: Action parameter specifies "V2".
2. **Determine comparison case**: Compare B (5) and C (5) → EQUAL.
3. **Retrieve delta vector**: For V2 EQUAL case, delta is [1, 0, 0, 0] (from rules).
4. **Apply delta**: 
   - A: 5 + 1 = 6
   - B: 5 + 0 = 5
   - C: 5 + 0 = 5
   - D: 8 + 0 = 8
5. **Clamp to zero**: All values are non-negative, so no changes needed.

## Cautions
- Ensure delta vector matches the valve and comparison case.
- Verify that all tank levels are non-negative after applying deltas.
- Unresolved cases (e.g., EQUAL for V2/V3) may require further data.