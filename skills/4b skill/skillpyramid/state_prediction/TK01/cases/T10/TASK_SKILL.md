# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a single valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. **Identify Valve**: Determine the active valve (V1: A/B, V2: B/C, V3: C/D) from the action parameter.
2. **Determine Comparison Case**: Compare the assigned tanks before opening the valve (HIGH, EQUAL, LOW).
3. **Retrieve Delta Vector**: Use predefined rules to get the delta vector for the valve and comparison case.
4. **Apply Delta Vector**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Values**: Ensure all tank levels are nonnegative.

## Retrieved Lessons
- **V1 (A/B comparison)**: 
  - **LOW (A < B)**: Delta `[-1, +1, 0, 0]` (e.g., A↓1, B↑1, C→, D→).
- **General Rule**: Delta vectors apply to all four tanks simultaneously, even if only two are involved.
- **Clamping**: Negative values are clamped to zero, not allowed to go below zero.

## Execution Checklist
1. **Identify Valve**: Confirm the action is "V1" (assigns tanks A and B).
2. **Compare Tanks**: Check A (0) < B (1) → comparison case is "LOW".
3. **Apply Delta Vector**: Use `[-1, +1, 0, 0]` for V1 with LOW.
4. **Update Tanks**:
   - A: max(0, 0 + (-1)) = 0
   - B: 1 + 1 = 2
   - C: 5 + 0 = 5
   - D: 8 + 0 = 8
5. **Output Result**: [0, 2, 5, 8].

## Cautions
- Delta vectors are based on observed trajectories and may require updates if new data contradicts current rules.
- Always verify that negative values are clamped to zero.
- This skill assumes the provided delta vectors are accurate for the given comparison case.