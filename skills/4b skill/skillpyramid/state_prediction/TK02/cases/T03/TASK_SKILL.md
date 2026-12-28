# Predict Water Levels After Valve Open

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve based on the comparison case and predefined delta vectors.

## Possible Strategies
1. **Identify the valve** specified in the action.
2. **Determine the comparison case** between the assigned tanks before opening the valve.
3. **Retrieve the delta vector** for the specified valve and comparison case from the rule table.
4. **Apply the delta vector** to all four tanks simultaneously.
5. **Clamp negative values** to zero if any tank's level becomes negative.

## Retrieved Lessons
- **V1 (A/B) with EQUAL comparison**: Delta vector is `[1, 0, 0, 0]` (A increases by 1, B remains the same, C and D unchanged).
- **Valve assignment**: V1 affects tanks A and B, V2 affects B and C, V3 affects C and D.
- **Delta application**: Apply the same vector to all four tanks, even if the valve is assigned to only two tanks.

## Execution Checklist
1. **Identify the valve**: The action specifies "V1".
2. **Determine comparison case**: Tanks A and B are equal (6 = 6), so comparison is "EQUAL".
3. **Retrieve delta vector**: For V1 and EQUAL, the delta vector is `[1, 0, 0, 0]`.
4. **Apply delta vector**:
   - A: 6 + 1 = 7
   - B: 6 + 0 = 6
   - C: 6 + 0 = 6
   - D: 2 + 0 = 2
5. **Clamp negative values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes the delta vector exists for the specified valve and comparison case.
- If the delta vector is not provided for the exact valve/comparison combination, the skill may fail.
- Always verify the delta vector against the problem's rules and retrieved skills.