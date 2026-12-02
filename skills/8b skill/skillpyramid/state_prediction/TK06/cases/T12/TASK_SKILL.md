# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A & B, V2: B & C, V3: C & D).
2. **Evaluate Comparison**: Compare the levels of the connected tanks to determine if the relationship is HIGH, LOW, or EQUAL.
3. **Apply Valve Rules**: Use the valve-specific rules for the comparison type to calculate changes:
   - **V3 (C & D)**:
     - **EQUAL (C = D)**: D decreases by 1, C remains unchanged.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V3 (C & D)**: For EQUAL comparisons, D decreases by 1, and C remains unchanged (based on state-prediction-tk06-h12 and state-prediction-tk06-h13).
- **Simultaneous Adjustments**: All changes occur simultaneously, and tank levels are clamped to ≥0 after adjustments.

## Execution Checklist
- **Verify Initial Levels**: Confirm the starting levels [A, B, C, D] are [8, 6, 5, 5].
- **Check Comparison**: Confirm C and D are equal (5 = 5).
- **Apply V3 Rule**: Decrease D by 1 (5 → 4), leave C unchanged (5).
- **Clamp Levels**: Ensure all levels are non-negative. D is 4, which is valid.
- **Final Levels**: [A, B, C, D] = [8, 6, 5, 4].

## Cautions
- **Rule Consistency**: Some skills suggest conflicting rules for V3's EQUAL case (e.g., B increases by 1). Prioritize rules that directly affect connected tanks (C and D).
- **Unobserved Cases**: Ensure no other tanks are indirectly affected unless explicitly stated in the rules.
- **Clamping**: Always set levels to zero if they drop below zero after adjustments.

Current observations and environment feedback always override this skill.