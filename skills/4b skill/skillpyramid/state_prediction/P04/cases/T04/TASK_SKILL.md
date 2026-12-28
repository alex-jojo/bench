# Predict Board After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g3 on cell C (row 1, column 3) with initial value 0, applying transition rules for glyph g3 and neighbor updates.

## Possible Strategies
1. Identify the glyph of the clicked cell (g3).
2. Check the clicked cell's original value (0).
3. Apply the rule for glyph g3 when the cell is 0: flip the cell to 1 and affect the left and down neighbors.
4. Simultaneously update all affected cells using the original board state before the click.
5. Clip at boundaries and ignore out-of-bounds neighbors.

## Retrieved Lessons
- **Glyph g3 rules**: When the cell is 0, flip to 1 and affect the left and down neighbors (state-prediction-p04-h03, state-prediction-p04-h19).
- **Neighbor updates**: Use the original board state to determine neighbor changes (state-prediction-p04-h01, state-prediction-p04-h03).

## Execution Checklist
1. **Identify the clicked cell**: Cell C (row 1, column 3) with glyph g3 and initial value 0.
2. **Flip the clicked cell**: Change C from 0 to 1.
3. **Update left neighbor (B)**: Change B from 0 to 1.
4. **Update down neighbor (D)**: Change D from 1 to 0.
5. **Apply changes simultaneously**: Use the original board state (100101001) to compute new values.
6. **Clip at boundaries**: No out-of-bounds neighbors for cell C.

## Cautions
- Ensure the left and down neighbors are correctly identified and updated.
- Verify that the original board state is used for all calculations.
- Boundary conditions (e.g., edge cells) are respected by clipping out-of-bounds neighbors.

Current observations and environment feedback always override this skill.