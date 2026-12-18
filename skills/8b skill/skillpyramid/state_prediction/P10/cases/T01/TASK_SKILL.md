# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g3 and value 1, applying glyph-specific transition rules to the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1)
2. Apply glyph-specific transition rules using the original board state
3. Toggle the clicked cell's value and update neighbors based on rules
4. Maintain boundary handling by ignoring non-existent neighbors

## Retrieved Lessons
- Use the `toggle-clicked-cell` atomic operation for value inversion
- Apply glyph-specific neighbor rules using the original board state
- Respect boundary conditions by ignoring non-existent neighbors
- Ensure all updates are applied simultaneously using the original state

## Execution Checklist
- Confirm the clicked cell (C) has glyph g3 and value 1
- Apply the transition rule for g3 when clicked value is 1:
  - Toggle the clicked cell (1 → 0)
  - Flip neighbors based on their original values
- Verify boundary cells (A, D, G, I) maintain correct neighbor counts
- Ensure no unintended modifications to neighboring cells

## Cautions
- Always use the original board state for calculations
- Do not trigger chained updates or neighbor-dependent rules
- Respect the "clip at board boundaries" constraint
- Validate that all changes are applied simultaneously

Current observations and environment feedback always override this skill.