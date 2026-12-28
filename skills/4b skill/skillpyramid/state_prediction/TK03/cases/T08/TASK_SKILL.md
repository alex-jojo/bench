# Valve Delta Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve based on the comparison case between its assigned tanks.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is being opened (V1, V2, or V3).
2. **Determine Comparison Case**: Compare the assigned tanks of the valve (e.g., A-B for V1, B-C for V2, C-D for V3) and classify the comparison as HIGH, EQUAL, or LOW.
3. **Retrieve Delta Vector**: Use the rule table to find the delta vector for the valve and comparison case.
4. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.
5. **Output Result**: Return the new tank levels after applying the delta.

## Retrieved Lessons
- **Valve V1 (A-B comparison)**: When the comparison is EQUAL (A = B), the delta vector is `[0, 0, 0, 0]` (no change to any tank). This is derived from the absence of conflicting rules and the problem's requirement that deltas are fixed for each case.
- **Valve V2 (B-C comparison)**: For EQUAL (B = C), the delta vector is `[-1, 0, -1, 0]` (A and C decrease by 1, B and D remain unchanged).
- **Valve V3 (C-D comparison)**: For EQUAL (C = D), the delta vector is `[-1, 0, -1, 0]` (A and C decrease by 1, B and D remain unchanged).

## Execution Checklist
1. **Identify Valve**: Confirm the valve to be opened (V1 in this case).
2. **Compare Assigned Tanks**: For V1, compare A (1) and B (1). Since they are equal, the comparison case is EQUAL.
3. **Fetch Delta Vector**: For V1 and EQUAL comparison, use the delta vector `[0, 0, 0, 0]`.
4. **Apply Delta**: Update all tanks using the delta vector:
   - A: max(0, 1 + 0) = 1
   - B: max(0, 1 + 0) = 1
   - C: max(0, 5 + 0) = 5
   - D: max(0, 9 + 0) = 9
5. **Output Result**: The resulting levels are [1, 1, 5, 9].

## Cautions
- Assumes consistent rule tables and accurate comparison case identification.
- If the comparison case is not explicitly covered by retrieved rules, use the default delta vector of `[0, 0, 0, 0]`.
- Always clamp negative values to zero after applying the delta.
- Current observations and environment feedback always override this skill.