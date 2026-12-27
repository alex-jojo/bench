# Valve State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a specific valve based on comparison cases and predefined delta vectors.

## Possible Strategies
1. **Identify the Valve**: Determine which valve is specified (V1, V2, or V3) and its assigned tanks.
2. **Compare Assigned Tanks**: Use the current levels of the valve's assigned tanks to determine the comparison case (HIGH, EQUAL, or LOW).
3. **Retrieve Delta Vector**: Apply the delta vector specific to the valve and comparison case.
4. **Apply Delta to All Tanks**: Update all four tanks simultaneously using the delta vector.
5. **Clamp Negative Values**: Ensure no tank level goes below zero.

## Retrieved Lessons
- **V1 (A/B comparison)**: For **EQUAL** (A = B), delta vector is `[0, +1, 0, 0]` (B increases by 1).
- **Delta Application**: Changes apply to all four tanks simultaneously, even if only two are involved.
- **Clamping**: Negative values are clamped to zero.

## Execution Checklist
1. **Identify Valve**: Confirm the action is "V1" (assigns tanks A and B).
2. **Compare Tanks**: Check A (6) and B (6) → **EQUAL**.
3. **Apply Delta**: Use delta `[0, +1, 0, 0]` from rules for V1 EQUAL.
4. **Update Tanks**:
   - A: 6 + 0 = 6
   - B: 6 + 1 = 7
   - C: 4 + 0 = 4
   - D: 7 + 0 = 7
5. **Clamp Values**: All values are non-negative, so no changes needed.

## Cautions
- Ensure the comparison is between the correct tanks for the valve (e.g., A/B for V1).
- Verify delta vectors match the specified valve and comparison case.
- If the delta vector is undefined for a case, use the most relevant rule from retrieved skills.
- Always clamp negative values to zero after applying deltas.

Current observations and environment feedback always override this skill.