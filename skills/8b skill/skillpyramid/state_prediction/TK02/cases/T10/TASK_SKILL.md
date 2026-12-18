# Predict Valve Effect on Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in four tanks after opening a specified valve (V1, V2, or V3) with a given comparison case (HIGH, EQUAL, or LOW) using pre-defined delta vectors.

## Possible Strategies
1. **Identify Valve and Comparison Case**: Confirm the valve (V1, V2, or V3) and comparison case (HIGH, EQUAL, or LOW) based on the initial tank levels.
2. **Retrieve Delta Vector**: Use the comparison case and valve to determine the delta vector from pre-defined rules.
3. **Apply Delta Simultaneously**: Update all four tanks (A, B, C, D) with the delta vector simultaneously.
4. **Clamp Values**: Ensure all tank levels are non-negative by clamping any negative values to zero.

## Retrieved Lessons
- **Valve V1 (A-B)**: 
  - **HIGH (A > B)**: Delta = `[-1, 0, 0, 0]` (A decreases by 1, others unchanged)
  - **LOW (A < B)**: Delta = `[+1, 0, 0, 0]` (A increases by 1, others unchanged)
  - **EQUAL (A = B)**: Delta = `[0, 0, 0, 0]` (No change)
- **Valve V2 (B-C)**: 
  - **HIGH (B > C)**: Delta = `[0, -1, 0, -1]` (B and D decrease by 1, others unchanged)
  - **LOW (B < C)**: Delta = `[-1, +1, 0, +1]` (A and D increase by 1, B decreases by 1, C unchanged)
  - **EQUAL (B = C)**: Delta = `[0, 0, 0, 0]` (No change)
- **Valve V3 (C-D)**: 
  - **HIGH (C > D)**: Delta = `[-1, -1, 0, +1]` (A and B decrease by 1, D increases by 1, C unchanged)
  - **LOW (C < D)**: Delta = `[-1, 0, -1, 0]` (A and C decrease by 1, others unchanged)
  - **EQUAL (C = D)**: Delta = `[-1, -1, +1, 0]` (A and B decrease by 1, C increases by 1, D unchanged)

## Execution Checklist
1. **Validate Valve**: Confirm the valve is V1, V2, or V3.
2. **Determine Comparison Case**:
   - For V1: Compare A and B.
   - For V2: Compare B and C.
   - For V3: Compare C and D.
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.
3. **Retrieve Delta Vector**:
   - Use the comparison case and valve to find the delta vector.
4. **Apply Delta**:
   - For each tank, calculate `next_state[i] = max(0, before[i] + delta[i])`.
5. **Output Result**: Return the updated levels [A, B, C, D].

## Cautions
- **Unobserved Cases**: HIGH/EQUAL rules for V1, V2, and V3 may behave differently if not explicitly defined.
- **Clamping Values**: Ensure all values are non-negative after applying deltas.
- **Simultaneous Updates**: Apply all deltas at once to maintain consistency.

Current observations and environment feedback always override this skill.