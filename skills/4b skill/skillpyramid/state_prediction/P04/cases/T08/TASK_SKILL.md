# Predict Board State After Clicking Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 on a 3x3 grid, applying the specific transition rules for glyph g2 based on the clicked cell's original value.

## Possible Strategies
1. Identify the clicked cell's position and original value.
2. Apply glyph g2's transition rules: flip the clicked cell and modify the left neighbor if the cell is 0.
3. Update the board state simultaneously using the original values before the click.

## Retrieved Lessons
- **Glyph g2 rules**: When clicked on a 0, flip the cell to 1 and toggle the left neighbor. (state-prediction-p04-h03)
- **Neighbor interactions**: Use the neighbor_table for (clicked, neighbor) pairs to determine final values. (state-prediction-p04-h08)
- **Boundary clipping**: Ensure out-of-bounds neighbors are ignored. (state-prediction-p04-h01)

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) with glyph g2.
2. **Check original value**: The clicked cell (B) is 0.
3. **Apply glyph g2 rules**:
   - Flip the clicked cell (B) from 0 → 1.
   - Toggle the left neighbor (A) from 1 → 0.
4. **Update the board state**:
   - Original state: A=1, B=0, C=1, D=1, E=0, F=1, G=0, H=1, I=0.
   - After click: A=0, B=1, C=1, D=1, E=0, F=1, G=0, H=1, I=0.
5. **Verify boundary conditions**: No out-of-bounds neighbors affected.

## Cautions
- Assumes the neighbor_table for g2 is applied as described.
- The rule for g2 when the cell is 0 is based on observed trajectory and may require further validation.
- Always use the original board state for simultaneous updates.