# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 when the clicked cell is 0, applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (G) has glyph g2 and value 0
2. Apply g2 transition rule: toggle the clicked cell and the cell two positions to the right (if valid)
3. Compute new board state using original values for simultaneous updates

## Retrieved Lessons
- **toggle-cell-value**: Base operation for inverting cell values
- **state-prediction-p08-h20**: Glyph-specific rule for g2: toggle cell and cell two positions to the right when value is 0
- **state-prediction-p08-h15**: Ensure simultaneous updates using original board state

## Execution Checklist
- **Verify Clicked Cell**: Confirm G is glyph g2 with value 0 (original board: 011000011)
- **Apply Transition Rule**: 
  - Toggle cell G (0 → 1)
  - Toggle cell I (column 3, 1 → 0)
- **Simultaneous Update**: Use original board state for all changes
- **Boundary Check**: Ensure cell two positions to the right exists (valid for column 1 → column 3)

## Cautions
- Glyph-specific rules may override base toggle behavior
- Always use original board state for simultaneous updates
- Verify cell positions match grid boundaries (no wrap-around)
- Do not trigger chained clicks or modify unintended cells

Current observations and environment feedback always override this skill.