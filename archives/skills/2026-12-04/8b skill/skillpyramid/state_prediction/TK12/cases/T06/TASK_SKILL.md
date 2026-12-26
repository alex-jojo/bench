# Tank Level Prediction After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in tanks A, B, C, D after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. **Identify the valve's connected tanks**: V2 connects B and C.
2. **Evaluate the comparison**: The comparison is EQUAL (B=1, C=1).
3. **Apply the valve's fixed adjustment for EQUAL comparison**:
   - For V2, the left tank (B) remains unchanged.
   - The right tank (C) remains unchanged.
4. **Enforce non-negative levels**: All tanks are already non-negative.

## Retrieved Lessons
- **adjust-left-tank-by-comparison**: For EQUAL comparisons, the left tank (B) remains unchanged.
- **state-prediction-tk12-h04**: Valves adjust only the left tank of their connected pair based on comparison.
- **state-prediction-tk12-h15**: Valves apply adjustments simultaneously to connected tanks without cascading effects.

## Execution Checklist
- **Input Validation**: Confirm the initial levels [2, 1, 1, 1] and valve V2.
- **Comparison Check**: Verify B=1 and C=1 (EQUAL).
- **Adjustment Application**:
  - Tank B (left) remains 1.
  - Tank C (right) remains 1.
- **Clamping**: Ensure all tanks are ≥0 (already satisfied).
- **Output**: Final levels [2, 1, 1, 1].

## Cautions
- Assumes fixed adjustment rules for valve comparisons; no cascading effects beyond the connected pair.
- Requires exact comparison evaluation before applying changes.
- If the comparison were HIGH or LOW, the left tank would change, but EQUAL results in no adjustment.