# Predict Board After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2, considering the cell's original value and neighbor modifications.

## Possible Strategies
1. Identify the glyph of the clicked cell (g2).
2. Check the clicked cell's original value (1).
3. Apply the flip-cell logic to toggle the cell and modify neighbors.
4. Use the neighbor_table_00_01_10_11 to determine neighbor updates based on the clicked cell's original value and neighbor's original value.

## Retrieved Lessons
- **flip-cell**: Handles flipping the clicked cell and applying neighbor modifications based on the glyph.
- **state-prediction-p01-h19**: Applies glyph-specific transitions for g1, g2, and g3.
- **state-prediction-p01-h12**: Uses flip-cell for core flipping logic.

## Execution Checklist
1. **Identify the clicked cell's glyph**: Confirm it is g2.
2. **Check the clicked cell's original value**: Confirm it is 1.
3. **Flip the clicked cell**: Change value from 1 to 0.
4. **Determine affected neighbors**:
   - For g2, right (H) and down (out of bounds) neighbors are modified.
   - Right neighbor (H) original value is 1. Use neighbor_table_00_01_10_11 for (clicked=1, neighbor=1) → 0.
5. **Update the board**:
   - G becomes 0.
   - H becomes 0.
   - Other cells remain unchanged.

## Cautions
- Ensure neighbor_table_00_01_10_10 is correctly applied for g2.
- Clip at board boundaries; ignore out-of-bounds neighbors.
- Do not chain clicks; apply all changes simultaneously.
- Current observations and environment feedback always override this skill.