# Predict V3 Effect Based on C-D Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V3, using the comparison result (LOW) between tanks C and D before activation.

## Possible Strategies
1. **Identify Valve and Comparison**: Confirm V3 is the active valve and the comparison is between tanks C and D.
2. **Apply Fixed Delta**: Use the predefined delta changes for V3 when the comparison is LOW (C < D).
3. **Simultaneous Updates**: Apply all four-tank changes at once, ensuring non-negative values.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons** (valve-effects-based-on-tank-comparisons): Valve effects are determined by the comparison of its assigned tanks (C and D for V3).
- **State Prediction TK12-H02**: For V3 with LOW comparison (C < D), the delta is [+1, +1, -1, 0] (A, B, C, D).
- **State Prediction TK12-H03**: Confirms that V3's effect on non-assigned tanks (A, B) occurs when the comparison is LOW.

## Execution Checklist
1. **Verify Tanks**: Confirm tanks C and D are the ones being compared (C=3, D=4).
2. **Determine Comparison**: Check if C < D (LOW) → apply delta [+1, +1, -1, 0].
3. **Apply Delta**:
   - A: 2 + 1 = 3
   - B: 1 + 1 = 2
   - C: 3 - 1 = 2
   - D: 4 + 0 = 4
4. **Clamp Values**: Ensure all values are ≥0 (no changes needed here).
5. **Output Result**: Final levels [3, 2, 2, 4].

## Cautions
- **Comparison Accuracy**: Ensure the comparison is between tanks C and D, not other pairs.
- **Delta Consistency**: Verify the delta applies simultaneously to all tanks, not sequentially.
- **Zero-Level Handling**: Clamp any negative values to 0, though this case does not require it.
- **Unverified Cases**: If the comparison were EQUAL or HIGH, different deltas would apply, but this scenario is based on LOW.

Current observations and environment feedback always override this skill.