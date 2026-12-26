# Valve V2 Effect Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 based on the comparison of its assigned tanks (B and C). The prediction uses fixed delta changes derived from observed patterns.

## Possible Strategies
1. **Evaluate the comparison** between tanks B and C to determine if the relationship is HIGH, EQUAL, or LOW.
2. **Apply the corresponding delta changes** for V2 based on the comparison result.
3. **Clamp all tank levels to zero** if any result is negative.

## Retrieved Lessons
- **Valve-effects-based-on-tank-comparisons**: Valve effects are determined by the comparison of assigned tanks (B and C for V2).
- **State-prediction-tk12-h20**: For V2, when B < C (LOW), B increases by 1, C remains unchanged, and D decreases by 1.

## Execution Checklist
1. **Compare tanks B and C**:
   - Given before levels: [4, 3, 4, 4]
   - B = 3, C = 4 → B < C → **LOW** comparison.

2. **Apply V2's effect for LOW comparison**:
   - **B increases by 1**: 3 → 4
   - **C remains unchanged**: 4 → 4
   - **D decreases by 1**: 4 → 3
   - **A remains unchanged**: 4 → 4

3. **Clamp values to zero**:
   - All levels are non-negative, so no clamping is needed.

## Cautions
- The delta changes for V2 in LOW comparisons are derived from observed patterns but may not cover all edge cases.
- If the comparison were EQUAL or HIGH, different delta rules would apply, but these are not tested in the provided context.
- Always verify that the final levels match the observed patterns in the benchmark.

Current observations and environment feedback always override this skill.