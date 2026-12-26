# Valve-Driven Tank Adjustment via Comparative Analysis

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the opened valve (V1 connects A and B).
2. **Compare Tank Levels**: Check the comparison status (HIGH, EQUAL, LOW) between the connected tanks.
3. **Apply Adjustment Rules**: Use the pre-defined rules for the comparison case to adjust the connected tanks.
4. **Propagate Changes**: Simultaneously update all four tanks with the adjustments.
5. **Clamp Levels**: Ensure all tank levels are non-negative by setting any negative values to zero.

## Retrieved Lessons
- **Valve Adjustment Logic**: When the comparison is EQUAL for V1, the left tank (A) increases by 1, and the right tank (B) remains unchanged. 
- **Indirect Tank Effects**: Opening V1 with an EQUAL comparison also decreases the D tank by 1, as observed in trajectory H07.
- **Clamping Mechanism**: If any tank level drops below zero after adjustments, it is clamped to zero.

## Execution Checklist
- **Verify Valve Connection**: Confirm V1 connects tanks A and B.
- **Compare Levels**: Check A and B values (6 and 6) to determine EQUAL comparison.
- **Apply Adjustment**: Increase A by 1 (to 7) and decrease D by 1 (to 1).
- **Update All Tanks**: Ensure B and C remain unchanged (6 and 6).
- **Clamp Levels**: Confirm all levels are non-negative (A=7, B=6, C=6, D=1).

## Cautions
- Assumes pre-defined adjustment rules for all comparison states.
- Directly affects connected tanks (A and B) and indirectly affects non-connected tanks (D) based on comparison.
- No direct interaction between non-connected tanks (e.g., V1 does not affect C or D beyond the indirect effect).

Current observations and environment feedback always override this skill.