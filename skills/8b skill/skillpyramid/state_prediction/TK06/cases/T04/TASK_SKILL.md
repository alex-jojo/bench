# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A & B; V2: B & C; V3: C & D).
2. **Compare Tank Levels**: Evaluate the comparison result (HIGH, LOW, or EQUAL) between the connected tanks using the initial levels.
3. **Apply Valve Rules**: Use the fixed adjustment rules for the comparison type and valve:
   - **V1 (A & B)**: 
     - **LOW (A < B)**: A decreases by 1, B remains unchanged.
     - **EQUAL (A == B)**: B decreases by 1, A remains unchanged.
     - **HIGH (A > B)**: A increases by 1, B remains unchanged.
   - **V2 (B & C)**: 
     - **LOW (B < C)**: C decreases by 1, B remains unchanged.
     - **EQUAL (B == C)**: B decreases by 1, C remains unchanged.
     - **HIGH (B > C)**: B increases by 1, C remains unchanged.
   - **V3 (C & D)**: 
     - **LOW (C < D)**: D decreases by 1, C remains unchanged.
     - **EQUAL (C == D)**: D decreases by 1, C remains unchanged.
     - **HIGH (C > D)**: D increases by 1, C remains unchanged.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve Effect Rules**: V1's LOW comparison (A < B) causes A to decrease by 1, while B remains unchanged (confirmed by state-prediction-tk06-h02 and state-prediction-tk06-h12).
- **Consistency Check**: All adjustments are applied simultaneously to connected tanks only, with no indirect effects on non-connected tanks.
- **Clamping Rule**: If any tank's level drops below zero after adjustments, set it to zero.

## Execution Checklist
- **Input Validation**: Confirm the current levels are in [A, B, C, D] order and the valve is V1, V2, or V3.
- **Comparison Check**: Verify the comparison result (HIGH, LOW, EQUAL) matches the initial levels of the connected tanks.
- **Adjustment Application**:
  - For V1's LOW comparison: Decrease A by 1, leave B unchanged.
  - For V2's LOW comparison: Decrease C by 1, leave B unchanged.
  - For V3's LOW comparison: Decrease D by 1, leave C unchanged.
- **Final Clamp**: Ensure all tank levels are non-negative.

## Cautions
- **Unresolved Cases**: V1's HIGH comparison (A > B) and V2/V3's EQUAL/HIGH cases lack observed examples and may require further data.
- **Indirect Effects**: Avoid assuming indirect effects on non-connected tanks unless explicitly stated in rules.
- **Clamping**: Always clamp levels to zero if negative after adjustments.

Current observations and environment feedback always override this skill.