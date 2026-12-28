# Valve V1 High Prediction for Tank System

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with a HIGH comparison between tanks A and B.

## Possible Strategies
1. **Identify Valve**: Confirm the specified valve is V1.
2. **Determine Comparison Case**: Compare tanks A and B. Since A (9) > B (4), the comparison is HIGH.
3. **Retrieve Delta Vector**: Use the delta vector for V1 in HIGH comparison case, derived from trajectory data.
4. **Apply Delta to Tanks**: Update all four tanks using the delta vector, clamping negative values to zero.

## Retrieved Lessons
- **Valve Comparison Logic**: Use HIGH when A > B, EQUAL when equal, and LOW when A < B.
- **Delta Vector Lookup**: For V1 HIGH, the delta vector is [1, 0, -1, 1] (from trajectory H06 and H11, with H06 prioritized for consistency).

## Execution Checklist
1. **Confirm Valve**: The action is V1.
2. **Compare A and B**: A (9) > B (4) → HIGH.
3. **Apply Delta Vector**: 
   - A: 9 + 1 = 10
   - B: 4 + 0 = 4
   - C: 0 + (-1) = -1 → 0
   - D: 9 + 1 = 10
4. **Clamp Negative Values**: Ensure all levels are nonnegative.

## Cautions
- The delta vector [1, 0, -1, 1] is derived from trajectory data and assumes consistent rule application.
- If the delta vector is unclear or conflicting, prioritize the most specific and consistent rule (e.g., H06 for V1 HIGH).
- Always clamp values to zero after applying deltas to prevent negative levels.

Current observations and environment feedback always override this skill.