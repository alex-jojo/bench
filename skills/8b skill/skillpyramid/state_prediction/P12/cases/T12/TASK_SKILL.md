# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (0)
2. Apply g2 transition rules: flip clicked cell and left neighbor
3. Maintain other cells unchanged
4. Verify boundary handling for edge cells

## Retrieved Lessons
- g2 transition rules: value 0 → flip self and left neighbor
- Simultaneous updates use original board values
- Boundary cells ignore non-existent neighbors

## Execution Checklist
- Confirm clicked cell is E (row 2, column 2) with value 0
- Flip clicked cell (E) from 0 to 1
- Flip left neighbor (D) from 1 to 0
- Keep all other cells unchanged
- Verify final state: 111011110

## Cautions
- Ensure no chained updates or sequential operations
- Verify boundary handling for edge cells
- Use original board values for all calculations

Current observations and environment feedback always override this skill.