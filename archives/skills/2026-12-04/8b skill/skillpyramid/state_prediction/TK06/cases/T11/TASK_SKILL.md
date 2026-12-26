# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. **Identify Valve Assignment**: Determine which tanks are connected to the specified valve (V1: A & B, V2: B & C, V3: C & D).
2. **Compare Assigned Tanks**: Use the before-state levels to determine the comparison result (HIGH, LOW, or EQUAL) between the connected tanks.
3. **Apply Valve Rules**: Use the valve-specific rules for the comparison type to calculate changes:
   - **V1 (A & B)**: 
     - **LOW (A < B)**: A decreases by 1, B unchanged.
     - **EQUAL (A == B)**: B decreases by 1, A unchanged.
     - **HIGH (A > B)**: A increases by 1, B unchanged.
   - **V2 (B & C)**: 
     - **LOW (B < C)**: B increases by 1, C unchanged.
     - **EQUAL (B == C)**: A increases by 1, B & C unchanged.
     - **HIGH (B > C)**: C increases by 1, B unchanged.
   - **V3 (C & D)**: 
     - **LOW (C < D)**: D decreases by 1, B increases by 1.
     - **EQUAL (C == D)**: B increases by 1, C & D unchanged.
     - **HIGH (C > D)**: C decreases by 1, D increases by 1, B decreases by 1.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V3 (C & D)**: For HIGH (C > D), C decreases by 1, D increases by 1, and B decreases by 1 (from state-prediction-tk06-h13).
- **Clamping**: Ensure all levels are non-negative after adjustments (from valve-effect-schema-based-on-tank-comparisons).

## Execution Checklist
- **Verify Comparison**: Confirm the comparison (HIGH, LOW, EQUAL) between the connected tanks using the before-state levels.
- **Apply Valve Rules**: Use the specific rules for the comparison type and valve.
- **Calculate Changes**: Adjust all connected tanks simultaneously.
- **Clamp Levels**: Set any negative levels to zero.

## Cautions
- **Unresolved Cases**: V3's HIGH case involves B's change, which may require further validation.
- **Simultaneous Adjustments**: Ensure all changes are applied at once to avoid partial updates.
- **Clamping**: Always set levels to zero if they drop below zero after adjustments.

Current observations and environment feedback always override this skill.