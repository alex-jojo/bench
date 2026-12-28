# State Prediction for Glyph g2 Click at H

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph 'g2' at position H (row 3, column 2) with a clicked cell value of 1.

## Possible Strategies
1. Identify the clicked cell's glyph and value (g2, 1).
2. Apply glyph-specific transition rules for 'g2' when the clicked cell is 1.
3. Determine affected neighbors based on the stencil (e.g., up, left, right).
4. Use neighbor_table_00_01_10_11 to update neighbor values based on (clicked, neighbor) pairs.

## Retrieved Lessons
- **base-cell-flip**: Toggles clicked cell value (0→1, 1→0).
- **state-prediction-p07-h05**: Applies g2-specific neighbor handling for clicked cell value 1.
- **state-prediction-p07-h17**: Uses glyph-specific stencils (e.g., up_left_down_right) for neighbor updates.

## Execution Checklist
1. Confirm clicked cell is H (row 3, column 2) with glyph 'g2' and value 1.
2. Apply base-cell-flip to toggle clicked cell (H) from 1→0.
3. Identify neighbors: up (E), left (G), right (I).
4. For each neighbor:
   - If original value is 0 and clicked is 1 → flip to 1 (neighbor_table_10 = 1).
   - If original value is 1 and clicked is 1 → flip to 0 (neighbor_table_11 = 0).
5. Update board state with new values.

## Cautions
- Ensure stencil (neighbor selection) matches glyph-specific rules.
- Clip out-of-bound neighbors and ignore non-affected cells.
- Verify neighbor_table entries for (clicked, neighbor) pairs.
- Do not chain clicks; apply all changes simultaneously.