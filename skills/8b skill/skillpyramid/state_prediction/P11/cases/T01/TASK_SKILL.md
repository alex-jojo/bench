# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 1, applying glyph-specific neighbor rules while preserving the original board state for simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and original value (1)
2. Determine neighbor stencil for g3 glyph based on original value
3. Apply neighbor updates using original values and clicked value
4. Compute new board state with simultaneous updates

## Retrieved Lessons
- For g3 glyph: When clicked with value 1, flip the clicked cell and its down-right neighbor (if exists)
- Use original board state for all calculations
- Clip at board boundaries and keep other cells unchanged

## Execution Checklist
- Confirm clicked cell is I (row 3, column 3) with value 1
- Apply g3 rule: Toggle clicked cell (1→0)
- Check down-right neighbor (out of bounds) - no action needed
- Preserve all other cells (A-H remain unchanged)
- Apply changes simultaneously using original board state

## Cautions
- Assumes neighbor_table_00_01_10_11 is available for g3
- Requires exact stencil definition for neighbor interactions
- No chained clicks or intermediate rewards

Current observations and environment feedback always override this skill.