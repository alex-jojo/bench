# Predict Glyph Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 at position E (row 2, column 2) when the clicked cell's original value is 1.

## Possible Strategies
1. Identify the glyph (g2) and original value (1) of the clicked cell (E).
2. Apply the flip-cell rules to toggle the clicked cell (E) from 1 to 0.
3. Update right (F) and down (G) neighbors based on the neighbor_table_00_01_10_11 using the original values of the clicked cell (1) and the neighbors (F=1, G=0).

## Retrieved Lessons
- **flip-cell**: Core logic for flipping the clicked cell and applying neighbor modifications based on the glyph.
- **state-prediction-p01-h19**: Delegates glyph-specific rules (g2 affects right and down neighbors).
- **state-prediction-p01-h12**: Framework for applying neighbor modifications using original board values.

## Execution Checklist
1. **Confirm the clicked cell** is E (row 2, column 2) with glyph g2 and original value 1.
2. **Flip the clicked cell** (E) from 1 to 0.
3. **Identify affected neighbors**:
   - Right neighbor F (original value 1).
   - Down neighbor G (original value 0).
4. **Apply neighbor_table_00_01_10_11**:
   - For F: (clicked=1, neighbor=1) → use neighbor_table entry for 11.
   - For G: (clicked=1, neighbor=0) → use neighbor_table entry for 10.
5. **Update the board** simultaneously using the original state before the click.

## Cautions
- Ensure neighbor_table entries are applied using the original values of the clicked cell and neighbors, not updated ones.
- Verify that the flip occurs before neighbor modifications.
- Clip at board boundaries (e.g., ignore cells outside the 3x3 grid).
- Do not chain clicks; apply all changes simultaneously.

Current observations and environment feedback always override this skill.