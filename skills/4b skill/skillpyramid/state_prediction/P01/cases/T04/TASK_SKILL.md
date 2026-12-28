# Predict Board After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific glyph (g1) on a 3x3 grid, applying glyph-specific rules for cell flips and neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (I) and its glyph (g1).
2. Check the original state of the clicked cell (0) and its neighbors (F and H).
3. Apply the flip-cell rule: flip the clicked cell from 0 to 1.
4. Use the neighbor_table for glyph g1 and clicked cell state 0 to determine how neighbors (F and H) are updated.
5. Apply all changes simultaneously using the original board state.

## Retrieved Lessons
- **flip-cell**: Flips the clicked cell and applies neighbor modifications based on the glyph and cell state.
- **state-prediction-p01-h19**: Applies state transitions for glyphs g1, g2, and g3 by delegating to flip-cell for core flipping logic.

## Execution Checklist
- **Identify clicked cell**: Button I (row 3, column 3) with glyph g1.
- **Check original state**: Clicked cell (I) is 0.
- **Determine neighbors**: F (row 2, column 3) and H (row 3, column 2).
- **Apply flip-cell**: Flip clicked cell (I) from 0 to 1.
- **Update neighbors**: Use neighbor_table for (clicked=0, neighbor=0) to set F and H to 1.
- **Final board state**: 111101111.

## Cautions
- Ensure the neighbor_table for glyph g1 and clicked cell state 0 is correctly applied.
- Verify that all changes are applied simultaneously using the original board state.
- The final board state must match the terminal reward criteria for the task.