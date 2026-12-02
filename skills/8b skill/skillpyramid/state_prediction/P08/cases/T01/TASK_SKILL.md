# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a click by applying glyph-specific transition rules to the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and its current value (0 or 1)
2. Apply the base toggle operation to invert the clicked cell's value
3. For glyph g3, toggle adjacent cells (up, down, left, right) if the original value was 1
4. Apply all changes simultaneously using the original board state
5. Clip at board boundaries and preserve other cells

## Retrieved Lessons
- Use the base toggle operation for value inversion (toggle-cell-value)
- Apply glyph-specific rules: g3 toggles adjacent cells when original value is 1
- Maintain original board state for simultaneous updates
- Clip at boundaries and ignore out-of-bounds cells

## Execution Checklist
- Confirm clicked cell's glyph and value from the observation
- Apply base toggle to invert clicked cell's value
- For glyph g3 with original value 1: toggle adjacent cells (up, down, left, right)
- Ensure all changes are applied to the original board state
- Clip at boundaries and leave other cells unchanged

## Cautions
- Transition rules for g1/g2 are not explicitly defined in retrieved skills
- Always use the original board state for simultaneous updates
- Adjacent cells are defined as up, down, left, right only
- Do not trigger chained clicks or modify cells beyond the grid boundaries

Current observations and environment feedback always override this skill.