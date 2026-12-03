# Glyph Transition Rules for g1, g2, and g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying state-dependent toggle rules for glyph g1, g2, or g3 with boundary clipping and simultaneous updates.

## Possible Strategies
1. Verify the clicked cell's glyph type (g1/g2/g3) and pre-click value (0/1)
2. Apply glyph-specific toggle rules using the original board state
3. Handle boundary conditions by ignoring non-existent neighbors
4. Calculate new state with all changes applied simultaneously

## Retrieved Lessons
- Use state-dependent toggling for g1/g2/g3 with boundary clipping
- Apply changes to the original board state, not the modified one
- Handle edge cases where neighbors exceed grid boundaries

## Execution Checklist
- Confirm clicked cell's glyph (g1) and value (1) from observation
- Identify affected cells: for g1=1, toggle itself (I) only (no right neighbor)
- Apply toggle to cell I (value 1 → 0)
- Maintain other cells unchanged (A=1, B=1, C=0, D=1, E=1, F=1, G=0, H=1)
- Verify new state matches expected pattern: 110111010

## Cautions
- Ensure all updates use the original board state (110111011)
- Verify boundary behavior (no right neighbor for cell I)
- Confirm value-dependent rule variations (g1=1 toggles only itself)
- Do not apply chained clicks or diagonal interactions

Current observations and environment feedback always override this skill.