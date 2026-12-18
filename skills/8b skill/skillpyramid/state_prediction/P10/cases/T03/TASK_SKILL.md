# Predict Board State for P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the board state after clicking a cell with glyph g3 when the clicked cell value is 0, applying glyph-specific transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Apply glyph-specific transition rules using the original board state
3. Calculate neighbor updates based on the original clicked value and neighbor values
4. Apply changes simultaneously using the original board state

## Retrieved Lessons
- Use the toggle-clicked-cell skill to invert the clicked cell's value
- Apply glyph-specific neighbor rules based on the original board state
- Maintain boundary handling by ignoring non-existent neighbors
- Ensure all changes are applied simultaneously using the original board state

## Execution Checklist
1. Confirm the clicked cell is I (position 9) with value 0
2. Identify the glyph as g3
3. Apply the transition rule for g3 when clicked value is 0:
   - Clicked cell (I) flips from 0 → 1
   - Neighbors are updated based on neighbor_table_00_01_10_11
   - For each neighbor, use original clicked value (0) and original neighbor value
4. Apply changes simultaneously using the original board state
5. Clip at board boundaries and ignore non-existent neighbors

## Cautions
- Assumes the rule table for g3 is available and correctly implemented
- Requires the original board state for accurate calculations
- No neighbor modifications are allowed unless explicitly defined in the glyph's rule table
- Boundary cells are handled by ignoring non-existent neighbors

Current observations and environment feedback always override this skill.