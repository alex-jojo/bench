# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specific valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D).
2. Determine the comparison result (HIGH, EQUAL, or LOW) between the valve's assigned tanks.
3. Apply the fixed four-tank change pattern based on the comparison result.
4. Clamp all tank levels to zero if negative.

## Retrieved Lessons
- **Valve V2 (B-C)**: When the comparison is **LOW** (B < C), **C increases by 1**. This is derived from the consistent rule in "valve-effects-based-on-tank-comparisons" and "state-prediction-tk10-h12".
- **Non-negativity constraint**: If any tank level becomes negative after changes, set it to zero.

## Execution Checklist
1. **Identify valve**: Confirm the valve is V2 (assigned to tanks B and C).
2. **Compare tanks**: Check if B < C (LOW). Given initial levels [8, 6, 7, 10], B=6, C=7 → LOW.
3. **Apply effect**: For V2 with LOW comparison, C increases by 1.
4. **Calculate new levels**:
   - A: 8 (no change)
   - B: 6 (no change)
   - C: 7 + 1 = 8
   - D: 10 (no change)
5. **Clamp values**: All levels are non-negative, so no adjustments needed.

## Cautions
- Ensure the comparison is evaluated between the correct tanks (B and C for V2).
- Verify that the four-tank change pattern is applied correctly based on the comparison.
- Handle non-negativity constraints by clamping values to zero if necessary.
- If the comparison result is not HIGH, EQUAL, or LOW, the skill cannot be applied directly; further observations are needed.