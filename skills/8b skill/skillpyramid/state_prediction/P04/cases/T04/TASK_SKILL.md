# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g3 glyph cell with value 0, following glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Apply the g3 transition rule: toggle the clicked cell and all cells in its row and column
3. Use the original board state for simultaneous updates
4. Clip at boundaries and preserve other cells

## Retrieved Lessons
- Use the flip-cell-value operation for toggling
- Apply row/column toggles for g3 cells
- Maintain original board state for simultaneous updates
- Clip at boundaries when accessing neighbors

## Execution Checklist
1. Confirm clicked cell is C (row 1, column 3) with value 0
2. Toggle cell C (0 → 1)
3. Toggle all cells in row 1 (A, B, C) and column 3 (C, F, I)
4. Apply changes simultaneously using original board state
5. Clip at boundaries (e.g., no right neighbor for column 3)
6. Verify final state matches transition rules

## Cautions
- Ensure all changes use original board values
- Respect boundary clipping for out-of-bounds cells
- Do not apply chained clicks or intermediate rewards
- Validate against observed patterns from retrieved skills

Current observations and environment feedback always override this skill.