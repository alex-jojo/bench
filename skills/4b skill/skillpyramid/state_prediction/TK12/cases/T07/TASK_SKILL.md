# Valve V1 Effect: EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 when the comparison between tanks A and B is EQUAL.

## Possible Strategies
1. **Evaluate A-B Comparison**: Confirm the comparison result (EQUAL) between tanks A and B.
2. **Apply V1's EQUAL Rule**: Use the predefined delta changes for V1 when A-B is EQUAL.
3. **Simultaneous Tank Updates**: Apply all four-tank changes at once.
4. **Clamp Negative Values**: Ensure all tank levels remain non-negative.

## Retrieved Lessons
- **state-prediction-tk12-h16**: For V1 with EQUAL comparison, A decreases by 1, B remains unchanged, and C/D remain the same.
- **valve-effects-based-on-tank-comparisons**: Valve effects are determined by the comparison of assigned tanks (A/B for V1), with fixed delta changes applied.
- **state-prediction-tk12-h02**: V1's EQUAL case reduces A by 1, leaving B, C, and D unchanged.

## Execution Checklist
1. **Confirm Comparison**: Verify that A = B (EQUAL) before activating V1.
2. **Apply Delta Changes**:
   - A: Subtract 1 (clamped to 0 if negative)
   - B: No change
   - C: No change
   - D: No change
3. **Validate Results**: Ensure all tank levels are non-negative.

## Cautions
- **Comparison Accuracy**: Ensure the A-B comparison is correctly evaluated before applying the valve.
- **Simultaneous Updates**: All tank changes must occur together, not sequentially.
- **Clamping Rules**: If any tank level would drop below 0, set it to 0.
- **Unverified Scenarios**: While the EQUAL case is well-supported, other comparisons (HIGH/LOW) may have different rules not tested here.

Current observations and environment feedback always override this skill.