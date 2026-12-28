# Predict Board After Clicking g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0, applying glyph-specific transition rules for neighbor updates.

## Possible Strategies
1. Identify the clicked cell (H) and confirm its glyph (g3) and value (0).
2. Apply the transition rules for g3 based on the cell's value before the click.
3. Determine affected neighbors using the stencil and neighbor_table_00_01_10_11.

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's value between 0 and 1 independently of its original state.
- **state-prediction-p11-h16**: For g3, flip the cell (0↔1) and leave neighbors unchanged.

## Execution Checklist
1. **Locate Clicked Cell**: Confirm H is at row 3, column 2 with glyph g3 and value 0.
2. **Check Cell Value**: The clicked cell is 0.
3. **Apply Glyph-Specific Rule**: For g3, flip the cell to 1 (0→1) and leave neighbors unchanged.
4. **Determine Affected Neighbors**: 
   - Neighbors are up (E), left (G), and right (I).
   - For g3, no neighbors are affected.
5. **Update Board State**:
   - Clicked cell (H) changes from 0 to 1.
   - No neighbors (E, G, I) are modified.

## Cautions
- Stencil definitions and neighbor_table specifics depend on glyph rules; ensure correct neighbor identification and value application.
- The transition rules for g3 are based on the cell's value before the click, but the problem's note about differing effects for 0 and 1 may require further clarification if not explicitly defined.