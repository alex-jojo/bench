# Predict Glyph g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the state transition rules for glyph g2 when clicking cell E (row 2, column 2) with an initial value of 1, producing the next board state.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its glyph (g2) and value (1).
2. Apply the g2 transition rule for a clicked value of 1: flip the clicked cell and adjust its neighbors based on the neighbor_table.
3. Update the board state using the original values and the neighbor_table rules.

## Retrieved Lessons
- **cell-flip-base**: Flips the clicked cell's state (0 ↔ 1).
- **state-prediction-p12-h08**: Defines glyph-specific neighbor rules for g2: if the cell is 1, flip the right and down neighbors.
- **state-prediction-p12-h11**: Confirms that glyph g2 with value 1 affects the clicked cell and its down and right neighbors.

## Execution Checklist
1. **Locate the clicked cell**: Cell E (row 2, column 2) has glyph g2 and value 1.
2. **Flip the clicked cell**: Change E from 1 → 0.
3. **Update neighbors**:
   - **Right neighbor (F)**: Original value 1 → flipped to 0.
   - **Down neighbor (H)**: Original value 1 → flipped to 0.
4. **Apply changes simultaneously**: Use the original board state for all updates.
5. **Clip boundaries**: Ignore out-of-bounds neighbors (none in this case).

## Cautions
- Ensure neighbor boundaries are respected and no chained clicks occur.
- Verify that the neighbor_table is correctly applied for the glyph and clicked value.
- Boundary conditions (e.g., no down neighbor for row 1) are ignored.

Current observations and environment feedback always override this skill.