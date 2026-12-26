# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 by applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Verify the clicked cell's glyph (g2) and value (1)
2. Apply g2's transition rule for value=1: toggle the cell and the cell to the right
3. Compute new board state using original values for all cells

## Retrieved Lessons
- **cell-toggle-rule**: Provides base toggle operation for individual cells
- **state-prediction-p01-h04**: Specifies g2's rule for value=1 (toggle cell and right neighbor)
- **state-prediction-p01-h12**: Confirms neighbor modification patterns for glyphs

## Execution Checklist
1. **Verify Glyph and Value**: Confirm the clicked cell is g2 with value 1 (e.g., button E in this case)
2. **Identify Affected Cells**: 
   - Primary cell: E (row 2, column 2)
   - Right neighbor: F (row 2, column 3)
3. **Apply Toggle Operation**:
   - Toggle E's value (1 → 0)
   - Toggle F's value (1 → 0)
4. **Preserve Other Cells**: All cells except E and F remain unchanged
5. **Simultaneous Update**: Apply changes based on original board state (011011011)

## Cautions
- **Boundary Handling**: If the clicked cell is in the rightmost column, skip the right neighbor toggle
- **State Independence**: The toggle applies regardless of adjacent cell values
- **No Chained Effects**: Only the specified cells are modified; no additional interactions occur

Current observations and environment feedback always override this skill.