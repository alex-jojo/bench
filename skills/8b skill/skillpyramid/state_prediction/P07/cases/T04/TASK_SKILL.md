# Predict Board State for P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 in benchmark P07, applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (H) has glyph g2 and value 1
2. Apply transition rules for g2 when value is 1
3. Compute new board state with simultaneous updates

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggle clicked g2 cell's value without neighbor changes
- **state-prediction-p07-h19**: For g2, if clicked cell is 1, flip diagonally down-left neighbor (but H is in bottom row, so no effect)
- **state-prediction-p07-h10**: For g2, use basic-flip for universal cell flipping

## Execution Checklist
1. **Identify Glyph**: Confirm H has glyph g2 (from initial observation)
2. **Check Value**: Verify clicked cell value is 1 (from initial observation)
3. **Apply Basic-Flip**: Toggle H from 1 to 0 (no neighbor changes)
4. **Preserve Neighbors**: Leave all adjacent cells unchanged
5. **Apply Simultaneously**: Execute changes using original board state

## Cautions
- Assumes basic-flip applies universally for g2
- No neighbor interactions for bottom row cells
- Always use original board state for calculations

Current observations and environment feedback always override this skill.