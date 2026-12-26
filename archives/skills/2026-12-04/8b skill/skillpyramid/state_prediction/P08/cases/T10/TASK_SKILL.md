# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g1 and value 1, applying glyph-specific transition rules to the original board configuration.

## Possible Strategies
1. Confirm the clicked cell's value (1) and glyph (g1)
2. Apply base toggle to cell E (position 2,2)
3. Propagate g1 transition rules to adjacent cells (B, D, F, H)
4. Maintain simultaneous state updates across all cells

## Retrieved Lessons
- Use the base toggle operation to invert the clicked cell's value (0 ↔ 1)
- For glyph g1, toggle adjacent cells when the original value was 1
- Apply all changes simultaneously using the original board state
- Clip at board boundaries (no action for out-of-bounds cells)
- Do not trigger chained clicks

## Execution Checklist
- Confirm clicked cell E has value 1 and glyph g1
- Toggle cell E's value to 0 (original value was 1)
- Toggle adjacent cells B, D, F, H (original values were 0)
- Keep all other cells unchanged (A, C, G, I remain 0)
- Validate simultaneous updates using original board state

## Cautions
- Transition rules for g1 require conditional neighbor toggling
- Always use the original board state for calculations
- Ensure no other cells are modified unintentionally
- Boundary cells have fewer neighbors (e.g., corner cells have only 2 neighbors)

Current observations and environment feedback always override this skill.