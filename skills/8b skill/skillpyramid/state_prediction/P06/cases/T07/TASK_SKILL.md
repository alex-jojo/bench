# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g2 when the clicked value is 1, applying value-dependent neighbor interactions.

## Possible Strategies
1. Identify the glyph of the clicked button (g2).
2. Determine the transition rule for g2 based on clicked value (1).
3. Calculate neighbor interactions using original board values.
4. Apply all changes simultaneously to compute the new board state.

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: Value-dependent neighbor interactions for g2 (flip cell, up, and left neighbors when value is 1).
- **state-prediction-p06-h17**: Glyph-specific transition rules for P06 instances.

## Execution Checklist
1. **Identify Glyph**: Confirm the clicked button (H) has glyph g2.
2. **Check Value**: Verify the clicked cell value is 1.
3. **Determine Neighbors**: For cell H (row 3, column 2), identify up neighbor E (row 2, column 2) and left neighbor G (row 3, column 1).
4. **Apply Flips**: 
   - Flip cell H (1 → 0).
   - Flip up neighbor E (1 → 0).
   - Flip left neighbor G (0 → 1).
5. **Simultaneous Update**: Apply changes using the original board state (010110010).
6. **Output Result**: New board state is 010100100.

## Cautions
- Ensure changes are applied simultaneously using the original board state.
- Verify neighbor positions relative to the clicked cell (H).
- Boundary conditions (e.g., edge cells) are handled by ignoring out-of-bounds neighbors.

Current observations and environment feedback always override this skill.