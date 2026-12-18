# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph button when the clicked cell is 0, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Determine the neighbor stencil for g3 glyph (left and up neighbors for button I)
3. Calculate new values using neighbor_table_00_01_10_11 based on original values
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- Use the toggle-clicked-cell skill to invert the clicked cell's value (0 → 1)
- Apply boundary handling for edge cells (button I has neighbors H and F)
- Maintain neighbor-agnostic behavior while applying glyph-specific rules
- Clip at board boundaries for neighbor calculations

## Execution Checklist
- Confirm clicked cell is I (row 3, column 3) with glyph g3
- Verify initial board state is 001110110 (A=0, B=0, C=1, D=1, E=1, F=0, G=1, H=1, I=0)
- Identify neighbors for I: H (left) and F (up)
- Apply g3 rule for clicked=0: 
  - Clicked cell (I) becomes 1
  - Neighbor H (1) becomes 0
  - Neighbor F (0) becomes 1
- Apply changes simultaneously using original state
- Output new board state: 001111101

## Cautions
- Ensure all changes are applied simultaneously using original state
- Clip at board boundaries for neighbor calculations
- Different glyph rules apply based on clicked cell value (0 vs 1)
- Do not trigger chained updates or neighbor-dependent rules
Current observations and environment feedback always override this skill.