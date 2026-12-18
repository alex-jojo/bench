# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with a specific glyph and value, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the board state.
2. Apply the glyph-specific transition rules using the original board state values.
3. Calculate the new state by toggling the clicked cell and any affected neighbors based on the glyph and original value.
4. Construct the new board state with simultaneous updates using the original values.

## Retrieved Lessons
- **toggle-cell-value**: Toggles the clicked cell's value (0 ↔ 1) without affecting neighbors.
- **state-prediction-p08-h14**: For glyph g1, if the original value was 0, toggle the cell directly below; for g2, toggle the cell directly below if original value was 0; for g3, toggle the cell directly to the right if original value was 0.
- **state-prediction-p08-h16**: All glyphs follow the pattern of toggling the clicked cell, with neighbor interactions based on the original value.

## Execution Checklist
1. **Identify Glyph and Value**: Confirm the clicked cell (B) has glyph `g1` and value `0`.
2. **Apply Glyph Rule**: For `g1` with original value `0`, toggle the cell directly below (E).
3. **Update Board State**:
   - Toggle B (0 → 1).
   - Toggle E (1 → 0).
4. **Construct New State**: Use the original board state values to compute the new state.

## Cautions
- Ensure all updates are based on the original board state values, not intermediate changes.
- Verify boundary conditions (e.g., no cell below B is out of bounds).
- If neighbor interactions are not specified, assume only the clicked cell is toggled.

Current observations and environment feedback always override this skill.