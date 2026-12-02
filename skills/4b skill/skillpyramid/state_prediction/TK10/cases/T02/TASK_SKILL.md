# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison between the valve's assigned tanks.

## Possible Strategies
1. **Determine the comparison result** between the valve's assigned tanks (e.g., V2 compares B and C).
2. **Apply the fixed effect** for the valve based on the comparison (HIGH, EQUAL, or LOW).
3. **Calculate new levels** by applying the effect to the connected tanks simultaneously.
4. **Clamp negative values** to zero if necessary.

## Retrieved Lessons
- **Valve V2 (B-C)**: When the comparison is **HIGH** (B > C), the effect is **[+1, -1, 0, -1]** (A increases by 1, B decreases by 1, C remains unchanged, D decreases by 1).
- **Consistency Check**: The rule for V2 HIGH is supported by multiple trajectories (e.g., H10, H13), though some steps show conflicting data (e.g., H05 Step 4). The skill assumes fixed, deterministic effects as per the problem's constraints.
- **Simultaneous Updates**: All tank changes occur at once, and negative values are clamped to zero.

## Execution Checklist
1. **Identify the valve** (V2 in this case) and its assigned tanks (B and C).
2. **Compare the assigned tanks**:
   - B = 8, C = 4 → B > C → **HIGH** comparison.
3. **Apply the fixed effect** for V2 HIGH:
   - A: 6 + 1 = 7
   - B: 8 - 1 = 7
   - C: 4 + 0 = 4
   - D: 5 - 1 = 4
4. **Verify the result**:
   - All values are non-negative, so no clamping is needed.
   - Final levels: [7, 7, 4, 4].

## Cautions
- **Data Inconsistencies**: Some trajectories (e.g., H05 Step 4) show conflicting behavior for V2, but the skill follows the fixed rules as defined in the problem.
- **Comparison Accuracy**: Ensure the comparison is evaluated correctly between the valve's assigned tanks.
- **Simultaneous Updates**: All tank changes must be applied at once, not sequentially.
- **Clamping**: If any tank level becomes negative after applying the effect, set it to zero.

Current observations and environment feedback always override this skill.