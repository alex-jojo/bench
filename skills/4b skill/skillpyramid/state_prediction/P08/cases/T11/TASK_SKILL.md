# Predict Glyph g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 0, applying transition rules for the glyph and its neighbors.

## Possible Strategies
1. Identify the clicked cell (A) and confirm its glyph (g3).
2. Verify the clicked cell's original value (0).
3. Apply glyph-specific transition rules for g3 with value 0.
4. Update neighbors based on the neighbor_table_00_01_10_11.

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighbors.
- **state-prediction-p08-h04**: For g3, if the cell is 1 → flip to 0; if 0 → no change.
- **neighbor_table_00_01_10_11**: No changes to neighbors for g3 when clicked cell is 0.

## Execution Checklist
1. **Identify the clicked cell**: A (row 1, column 1) with glyph g3.
2. **Check the cell's original value**: 0.
3. **Apply glyph-specific rule for g3**: Since the cell is 0, no change.
4. **No neighboring cells are modified**: Clipped at boundaries, no chained clicks.
5. **Apply all changes simultaneously**: Use the original board state for calculations.

## Cautions
- Rules for glyph g3 may vary based on neighbor values and clicked cell state.
- Ensure neighbor_table is correctly applied for all cases.
- The terminal reward confirms rules apply independently of the goal.

Current observations and environment feedback always override this skill.