# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules while respecting boundary clipping and simultaneous updates.

## Possible Strategies
1. **Identify the target cell**: Confirm the clicked cell is F (row 2, column 3) with value 1.
2. **Apply g2 transition rule**: For g2 cells with value 1, toggle the cell itself (no neighbor effects observed in the trajectory).
3. **Simultaneous update**: Apply changes using the original board state before the click.
4. **Boundary clipping**: Ensure no out-of-bound adjustments are made.

## Retrieved Lessons
- **cell-toggle-rule**: Toggles the clicked cell's value (0 ↔ 1) without affecting neighbors.
- **state-prediction-p01-h03**: For g2 cells with value 1, only the cell itself is toggled.
- **state-prediction-p01-h08**: For g2 cells, if value is 1, toggle the cell and right neighbor (if exists). Since F is in column 3 (rightmost), no right neighbor exists.

## Execution Checklist
- **Verify cell identity**: Confirm the clicked cell is F (row 2, column 3) with value 1.
- **Apply toggle**: Change F's value from 1 to 0 using the original board state.
- **Leave others unchanged**: Ensure all other cells (A-I) retain their original values.
- **Check boundaries**: Confirm no out-of-bound adjustments are made (F is in column 3, no right neighbor).

## Cautions
- **No neighbor effects**: Only the clicked cell (F) is toggled; no adjacent cells are modified.
- **Boundary behavior**: Right neighbor toggling is skipped for column 3 cells.
- **Simultaneous updates**: All changes are applied based on the original board state before the click.

Current observations and environment feedback always override this skill.