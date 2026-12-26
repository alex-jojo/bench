# Predict Board State After g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting board state after clicking a glyph g3 cell with value 1, applying glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Verify the clicked cell (A) has value 1 before the click
2. Apply g3 transition rule for value 1: toggle clicked cell and adjacent cells
3. Simultaneously update all affected cells using the original board state

## Retrieved Lessons
- For glyph g3, clicking a cell with value 1 toggles the clicked cell and adjacent cells (up, down, left, right)
- Changes must use the original board state for simultaneous updates
- Neighboring cells are only modified when the original cell value was 1
- Boundary cells only affect valid adjacent cells within the 3x3 grid

## Execution Checklist
- Confirm clicked cell (A) has value 1 before the click
- Toggle clicked cell (A) from 1 → 0
- Toggle adjacent cells (B and D) from their original values (1 → 0 and 1 → 0)
- Leave all other cells unchanged (C, E, F, G, H, I remain as 0, 1, 1, 0, 0, 0)
- Apply all changes simultaneously using the original board state

## Cautions
- Transition rules for same glyphs differ between 0/1 values
- Always use the original board state for simultaneous updates
- Adjacent cells are only modified when the original cell value was 1
- Edge cells (like A) only affect valid adjacent cells within the grid

Current observations and environment feedback always override this skill.