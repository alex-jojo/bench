# Predict Glyph Transition

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1, given the initial board state and the cell's original value.

## Possible Strategies
1. Identify the clicked cell (B) and its glyph (g1).
2. Check the clicked cell's original value (1).
3. Apply glyph-specific transition rules for g1 when the cell is 1.
4. Update the clicked cell and its neighbors based on the rules.

## Retrieved Lessons
- **cell-value-flip**: Toggles the clicked cell's value (0 ↔ 1) regardless of glyph.
- **state-prediction-p03-h08**: For g1 cells, toggle the cell's value and apply neighbor rules.
- **state-prediction-p03-h20**: For g1, if clicked is 1, set left and right neighbors to 0 and 1 based on original state.

## Execution Checklist
1. **Locate the clicked cell**: Button B (row 1, column 2) with glyph g1.
2. **Check initial value**: B is 1.
3. **Apply g1 rules for value 1**:
   - Toggle B from 1 → 0.
   - Set left neighbor (A) to 0 (original value 1).
   - Set right neighbor (C) to 1 (original value 0).
4. **Update neighbors**:
   - A: 0 (original 1 → 0).
   - C: 1 (original 0 → 1).
5. **Apply simultaneous updates** using the original board state.

## Cautions
- Stencil rules depend on glyph type (g1 affects left and right neighbors).
- Neighbor updates use original values before the click.
- Ensure no chained clicks or boundary violations.
- The final board state is 001011000 after the transition.