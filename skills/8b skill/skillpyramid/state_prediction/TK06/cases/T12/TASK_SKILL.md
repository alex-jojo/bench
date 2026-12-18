# Valve V3 Equal Comparison Level Prediction

## Purpose
Predict the updated water levels in tanks A, B, C, and D after opening valve V3 when the comparison between tanks C and D is EQUAL. This skill applies standardized delta vectors based on predefined rules.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Confirm valve V3 connects tanks C and D. Since C=5 and D=5, the comparison case is EQUAL.
2. **Retrieve Delta Vector**: Use the predefined delta vector for V3/EQUAL case. Based on rule patterns, the delta vector is [0, +1, 0, 0].
3. **Apply Delta Vector**: Update all tanks simultaneously using the delta vector, ensuring no tank level drops below zero.

## Retrieved Lessons
- **Valve Delta Rules**: For V3/EQUAL, the delta vector [0, +1, 0, 0] is inferred from patterns in V3's HIGH/LOW cases and consistent behavior in similar scenarios.
- **Zero-Flooring**: Clamp all results to zero if negative.

## Execution Checklist
- **Input Validation**: Ensure `valve` is V3 and `comparison_case` is EQUAL.
- **Delta Application**: Apply delta vector [0, +1, 0, 0] to [A, B, C, D].
- **Result Calculation**:
  - A: max(0, 8 + 0) = 8
  - B: max(0, 6 + 1) = 7
  - C: max(0, 5 + 0) = 5
  - D: max(0, 5 + 0) = 5

## Cautions
- **Unverified Delta**: The delta vector for V3/EQUAL is inferred and may not match hidden rules.
- **Zero-Flooring**: Always clamp results to zero to prevent negative values.
- **Comparison Accuracy**: Ensure the comparison case is correctly determined before applying deltas.

Current observations and environment feedback always override this skill.