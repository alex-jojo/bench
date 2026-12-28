# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph g1 cell with value 0, applying transition rules to affected neighbors.

## Possible Strategies
1. Identify the clicked cell (B) and confirm its glyph (g1) and original value (0).
2. Apply the transition rules for glyph g1 when the clicked cell is 0.
3. Update the board state using the neighbor_table entries for (clicked, neighbor) = 00, 01, 10, 11.

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's value (0 → 1) independently of neighbors.
- **state-prediction-p11-h16**: Applies neighbor rules for g1, flipping neighbors based on their original values.
- **state-prediction-p11-h07**: Uses neighbor_table entries to determine neighbor updates.

## Execution Checklist
1. **Locate the clicked cell**: Button B (row 1, column 2) has glyph g1 and value 0.
2. **Verify clicked cell value**: Confirmed as 0.
3. **Apply base-cell-flip**: Flip B from 0 → 1.
4. **Identify neighbors**: A (0), E (0), C (0).
5. **Apply neighbor_table rules**: For g1 with clicked value 0:
   - Neighbor value 0 → remains 0.
   - Neighbor value 1 → flipped to 0.
6. **Update board state**: 
   - B becomes 1.
   - Neighbors A, E, C remain 0.
   - Other cells unchanged.

## Cautions
- Assumes neighbor_table for g1 with clicked value 0 is correctly applied.
- No cross-benchmark assumptions made.
- Boundary cells (edges of the board) are treated as having no neighbors.
- Current observations and environment feedback always override this skill.