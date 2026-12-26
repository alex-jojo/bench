# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the opened valve (V3 connects C and D).
2. **Compare Tank Levels**: Evaluate the comparison result (HIGH, LOW, or EQUAL) between the connected tanks (C and D).
3. **Apply Valve Rules**: Use the fixed adjustment rules for the comparison type to calculate changes for all tanks.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V3 (C and D)**:
  - **HIGH (C > D)**: C decreases by 1, D increases by 1.
  - **EQUAL (C = D)**: No change.
  - **LOW (C < D)**: C increases by 1, D decreases by 1.
- **Non-Negative Constraint**: All tank levels must be ≥ 0 after adjustments.

## Execution Checklist
- **Input Validation**: Confirm the initial levels [A, B, C, D] and the valve action (V3).
- **Comparison Check**: Verify that the comparison between C and D is HIGH (C=7 > D=5).
- **Apply Rule**: For HIGH comparison, decrease C by 1 and increase D by 1.
- **Calculate New Levels**:
  - A remains unchanged: 1
  - B remains unchanged: 5
  - C becomes 7 - 1 = 6
  - D becomes 5 + 1 = 6
- **Clamp Levels**: Ensure all levels are ≥ 0 (already satisfied).

## Cautions
- **Unobserved Cases**: The skill assumes the rules for HIGH, LOW, and EQUAL comparisons are consistent with the provided examples.
- **Simultaneous Adjustments**: Changes to C and D occur simultaneously; no intermediate states are considered.
- **No Indirect Effects**: Only the tanks connected to the valve (C and D) are modified; A and B remain unchanged.

Current observations and environment feedback always override this skill.