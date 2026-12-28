# Predict Glyph Transition State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph (g1, g2, or g3) based on the clicked cell's value and glyph-specific rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply glyph-specific transition rules based on the cell's value (0 or 1).
3. Determine affected neighbors and compute new values using neighbor_table entries.

## Retrieved Lessons
- **Glyph g2**: When clicked on a cell with value 0, flip the cell and toggle the left neighbor. When clicked on a cell with value 1, flip the cell and toggle the right neighbor.
- **Neighbor Table**: Use the neighbor_table_00_01_10_11 to determine neighbor updates based on the clicked cell's original value and neighbor's original value.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) has glyph g2.
2. **Check the clicked cell's value**: Before the click, H is 0.
3. **Apply g2 rule for value 0**: 
   - Flip H from 0 → 1.
   - Toggle the left neighbor (G) from 0 → 1.
4. **Update the board**:
   - Original board: A B C D E F G H I = 0 1 0 0 0 1 0 0 0.
   - After click: G becomes 1, H becomes 1.
   - New board: 0 1 0 0 0 1 1 1 0.

## Cautions
- Exact neighbor_table entries are not provided; rely on problem description for rule application.
- Boundary conditions (e.g., edge cells) are respected by clipping out-of-bounds neighbors.
- The rule for g2 when the clicked cell is 0 is based on the provided trajectory and may require further validation.