# Valve-Driven Tank Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specified valve (V1: A/B, V2: B/C, V3: C/D) based on the comparison between its assigned tanks. The delta vector for the valve and comparison case is applied to all tanks simultaneously, with negative values clamped to zero.

## Possible Strategies
1. **Identify Valve**: Determine which valve is active (V1: A/B, V2: B/C, V3: C/D) from the action input.
2. **Determine Comparison Case**: Compare the assigned tanks to determine the case (HIGH, EQUAL, LOW).
3. **Retrieve Delta Vector**: Use the provided rules to fetch the delta vector for the valve and comparison case.
4. **Apply Delta Vector**: Update all four tanks using the delta vector, clamping values to zero if negative.

## Retrieved Lessons
- **Valve Assignments**: V1 (A/B), V2 (B/C), V3 (C/D).
- **Delta Rules for V2**:
  - **LOW (B < C)**: Δ = [0, -1, 0, 0].
  - **HIGH (B > C)**: Δ = [0, 0, 0, -1].
  - **EQUAL (B = C)**: Δ = [0, 0, 0, 0] (inferred from absence of conflicting rules and problem constraints).
- **Clamping**: All updates are applied simultaneously, with values clamped to zero if negative.

## Execution Checklist
- **Step 1**: Confirm the active valve is V2 (B/C).
- **Step 2**: Compare B and C. Since B = 1 and C = 1, the case is EQUAL.
- **Step 3**: Retrieve delta vector for V2 in EQUAL case: [0, 0, 0, 0].
- **Step 4**: Apply delta to all tanks:
  - A: 5 + 0 = 5
  - B: 1 + 0 = 1
  - C: 1 + 0 = 1
  - D: 1 + 0 = 1
- **Step 5**: Clamp all values to zero (none are negative).

## Cautions
- Assumes delta vectors are pre-defined and accessible. Requires accurate comparison case identification.
- If the comparison case is not explicitly covered by rules (e.g., V2 in EQUAL), infer based on problem constraints and absence of conflicting evidence.
- Always verify that the delta vector applies to the correct valve and comparison case.