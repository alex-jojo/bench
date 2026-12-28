# Predict Board After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph on a 3x3 grid, applying transition rules for glyph g1.

## Possible Strategies
1. Identify the clicked cell (I) and confirm its glyph (g1) and value (1).
2. Apply the g1 transition rules: flip the clicked cell's value (1 → 0) and leave neighbors unchanged.
3. Compute the new board state by updating the clicked cell and affected neighbors.

## Retrieved Lessons
- **Glyph g1**: Flips the clicked cell (0 ↔ 1) and has no neighbor interactions (state-prediction-p04-h08).
- **Grid Positioning**: Cell I (row 3, column 3) has neighbors only to the left (H) and no right/down neighbors (state-prediction-p04-h03).
- **Neighbor Table**: For g1, the neighbor_table_00_01_10_11 is not applicable as no neighbors are affected (state-prediction-p04-h01).

## Execution Checklist
1. **Identify the clicked cell**: I (row 3, column 3) with glyph g1 and value 1.
2. **Apply g1 rule**: Flip the clicked cell from 1 → 0. No neighbors are affected.
3. **Update board state**: 
   - Original state: 000101011 (A B C D E F G H I).
   - After click: I changes from 1 → 0. Neighbors (H) remain unchanged.
   - New state: 000101010.

## Cautions
- Ensure the stencil correctly identifies affected neighbors (none for g1).
- Verify that the neighbor_table is applied accurately for the clicked value and neighbor combinations.
- Boundary conditions (e.g., edge cells) are respected by clipping out-of-bounds neighbors.