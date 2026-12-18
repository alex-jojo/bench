# Valve State Prediction (TK03-H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve, considering the comparison case between its connected tanks.

## Possible Strategies
1. Identify the valve (V1, V2, or V3) and its connected tanks.
2. Determine the comparison case (HIGH, EQUAL, LOW) between the connected tanks using the initial levels.
3. Retrieve the delta vector for the valve and comparison case from predefined rules.
4. Apply the delta vector to all four tanks simultaneously, clamping negative values to zero.

## Retrieved Lessons
- **Valve Delta Vector Application**: Use predefined delta vectors for specific valve-comparison case pairs. For V1 HIGH, the delta vector is [0, 0, 0, 0] (from `valve-delta-vector-application`).
- **Comparison Case Determination**: For V1 (A-B), compare A and B. If A > B, the comparison case is HIGH.
- **Delta Vector Application**: Apply the delta vector to all four tanks simultaneously using `next_state[i] = max(0, before[i] + delta[i])`.

## Execution Checklist
1. **Identify Valve**: Confirm the specified valve is V1.
2. **Determine Comparison Case**: 
   - Compare A (6) and B (2). Since 6 > 2, the comparison case is HIGH.
3. **Retrieve Delta Vector**: 
   - For V1 HIGH, the delta vector is [0, 0, 0, 0].
4. **Apply Delta Vector**: 
   - Update all tanks: 
     - A: max(0, 6 + 0) = 6
     - B: max(0, 2 + 0) = 2
     - C: max(0, 8 + 0) = 8
     - D: max(0, 9 + 0) = 9
5. **Clamp Negative Values**: All values are non-negative, so no changes needed.

## Cautions
- Assumes the delta vector for V1 HIGH is [0, 0, 0, 0] based on retrieved skills.
- Ensures all updates are applied simultaneously and clamped to zero.
- No changes occur for V1 HIGH as per the retrieved rules.
Current observations and environment feedback always override this skill.