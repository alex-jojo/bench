# Predict Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g1 cell with value 1, applying transition rules and neighbor effects.

## Possible Strategies
1. Identify the clicked cell (E) and its glyph (g1).
2. Check the cell's original value (1).
3. Apply the g1 transition rule: flip the clicked cell's value (1 → 0).
4. Apply neighbor effects based on the stencil and neighbor_table.

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighbors.
- **state-prediction-p08-h09**: For g1, neighbor effects are directly below for 0 and directly above for 1. Since the clicked cell is 1, the neighbor above (B) is affected.

## Execution Checklist
1. **Identify the clicked cell**: E (row 2, column 2) with glyph g1.
2. **Check the cell's original value**: 1.
3. **Flip the clicked cell's value**: 1 → 0.
4. **Apply neighbor effects**:
   - **Neighbor above (B)**: Original value 0 → flipped to 1 (based on g1 rules for clicked=1 and neighbor=0).
   - **Other neighbors (D, F, G)**: No changes (no stencil effects for these cells).
5. **Generate new board state**:
   - A: 1
   - B: 1
   - C: 1
   - D: 0
   - E: 0
   - F: 1
   - G: 1
   - H: 0
   - I: 1

## Cautions
- Stencil application depends on glyph-specific rules; neighbor_table entries must be correctly mapped for each neighbor.
- Ensure no chained clicks or boundary clipping errors.
- The terminal reward is determined by matching the goal state, not by intermediate steps.