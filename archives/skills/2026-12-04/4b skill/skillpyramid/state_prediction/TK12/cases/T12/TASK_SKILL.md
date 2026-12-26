# Valve Effect Prediction for V2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 based on the comparison between tanks B and C.

## Possible Strategies
1. **Evaluate the B-C comparison**: Determine if B > C (HIGH), B = C (EQUAL), or B < C (LOW).
2. **Apply V2's effect**: Based on the comparison result, apply the fixed delta changes to all four tanks.
3. **Clamp negative values**: Ensure all tank levels are non-negative by clamping any negative values to zero.

## Retrieved Lessons
- **Valve Effects Based on Tank Comparisons**: V2's effect depends on the comparison of B and C. For LOW (B < C), C increases by 1 and D decreases by 1.
- **State Prediction T12-H02**: Confirms that V2's effect on C and D is determined by the B-C comparison, with no direct effect on A or B in LOW cases.
- **Zero-Clamping**: All tank levels are clamped to zero if negative after applying changes.

## Execution Checklist
1. **Identify B-C comparison**:
   - Current levels: B = 0, C = 10 → B < C (LOW).
2. **Apply V2's effect**:
   - For LOW (B < C): 
     - A remains unchanged (5 → 5).
     - B remains unchanged (0 → 0).
     - C increases by 1 (10 → 11).
     - D decreases by 1 (5 → 4).
3. **Clamp negative values**:
   - All levels are non-negative, so no clamping is needed.

## Cautions
- Ensure the comparison is strictly between B and C.
- Verify that the delta changes match the benchmark's valve definitions.
- If the comparison result is EQUAL, no changes occur.
- Always clamp values to zero after applying changes, even if the result is positive.