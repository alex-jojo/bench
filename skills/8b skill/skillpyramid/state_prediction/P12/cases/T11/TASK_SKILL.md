# Unified Glyph Transition Rules for g1, g2, g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1, applying value-dependent neighbor interaction rules for 3x3 grids.

## Possible Strategies
1. Identify the clicked cell (G) and confirm its glyph (g3) and value (1)
2. Apply g3 transition rules: flip the clicked cell regardless of its value
3. Verify no neighbor interactions are required for g3
4. Generate the new board state with only the clicked cell updated

## Retrieved Lessons
- For g3 glyphs, the transition rule is to always flip the clicked cell (0↔1) with no neighbor effects
- Simultaneous updates use the original board state
- Boundary clipping is applied but not needed here as G is a corner cell

## Execution Checklist
- Confirm clicked cell G has glyph g3 and value 1
- Flip G's value from 1 to 0
- Maintain all other cells unchanged
- Output the new board state as 101100011

## Cautions
- No neighbor interactions occur for g3 clicks
- Ensure all updates are based on the original board state
- Verify boundary cells don't have non-existent neighbors

Current observations and environment feedback always override this skill.