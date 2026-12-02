# Valve Effect Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels after opening valve V1, given the initial levels and comparison result.

## Possible Strategies
1. Compare tanks A and B to determine the comparison result (HIGH, EQUAL, LOW).
2. Apply V1's effect based on the comparison result:
   - If comparison is HIGH (A > B): A decreases by 1.
   - If comparison is EQUAL or LOW (A = B or A < B): A increases by 1.
3. Apply changes to tanks A and B simultaneously.
4. Clamp tank levels to ≥0 if negative.

## Retrieved Lessons
- **valve-comparison-pattern**: Comparison logic applies to valve's assigned tanks (A-B for V1).
- **state-prediction-tk02-h14**: V1's effect is determined by A-B comparison:
  - HIGH (A > B): A → -1, B → 0.
  - EQUAL/LOW (A = B or A < B): A → +1, B → 0.

## Execution Checklist
1. **Compare A and B**: 
   - Initial levels: A=4, B=8 → A < B → COMPARISON: LOW.
2. **Apply V1's effect**:
   - LOW → A increases by 1 (A=4 → 5), B remains unchanged (8).
3. **Update all tanks**:
   - A=5, B=8, C=5, D=6 (no changes to C/D).
4. **Verify non-negativity**: All levels ≥0.

## Cautions
- Only apply changes to tanks assigned to the valve (A-B for V1).
- Ensure comparison is between the correct tanks (A-B for V1).
- No clamping is needed in this case, but always apply after changes.
- Unresolved cases (e.g., V2/EQUAL) require further data, but V1's rules are confirmed here.