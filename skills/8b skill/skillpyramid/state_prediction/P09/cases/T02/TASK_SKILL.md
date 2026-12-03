# Glyph-Specific Toggle Rules for g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g3 glyph with value 0 using state-dependent toggle mechanics and boundary handling.

## Possible Strategies
1. Verify the clicked cell (G) has glyph g3 and value 0
2. Apply g3 toggle rule for value 0: toggle itself
3. Apply changes to all cells simultaneously using the original board state
4. Confirm boundary handling (no neighbors to toggle for corner cells)

## Retrieved Lessons
- Use the g3 toggle rule: value 0 → toggle itself
- Apply changes based on original board state (011100010)
- Ignore non-existent neighbors (G is at row 3, column 1)

## Execution Checklist
- Confirm clicked cell G has value 0 (original state: 0)
- Toggle cell G (position 7 in A-I order)
- Keep all other cells unchanged
- Verify final state: 011100110

## Cautions
- Ensure no chained clicks occur
- Verify boundary handling for corner cells
- Use original board state for all calculations

Current observations and environment feedback always override this skill.