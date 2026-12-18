# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g3 when the clicked cell is 1, applying glyph-specific transition rules and neighbor interactions based on the original board values.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its original value (1).
2. Apply the transition rule for g3: toggle the clicked cell itself (0↔1) and check if neighbor interactions are required based on the original value.
3. Use the neighbor_table_00_01_10_11 for g3 to determine neighbor updates, considering the original clicked value (1) and neighbor values.
4. Compute the new board state by applying changes simultaneously using the original board values.

## Retrieved Lessons
- **Toggle Core Operation**: Use `toggle-cell-value` to flip the clicked cell's value (0↔1) as the base operation for all glyphs.
- **Neighbor Interactions**: For g3, if the original value is 0, toggle the cell directly to the right. Since the clicked value is 1, no neighbor toggles are applied.
- **Boundary Handling**: Clip changes at board boundaries; no changes for out-of-bound neighbors.

## Execution Checklist
1. **Identify Glyph and Value**: Confirm the clicked cell (F) has glyph g3 and value 1.
2. **Apply Core Toggle**: Toggle the clicked cell (F) from 1 to 0 using `toggle-cell-value`.
3. **Check Neighbor Rules**: Since the original value is 1, no neighbor toggles are applied.
4. **Update Board State**: Apply the change to the original board state, leaving neighbors unchanged.

## Cautions
- Assumes the absence of neighbor interactions for g3 when the clicked value is 1.
- Respects board boundaries; no changes for out-of-bound neighbors.
- Requires accurate identification of the clicked cell's position and glyph.
Current observations and environment feedback always override this skill.