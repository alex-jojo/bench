# Predict Glyph Transition State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph (g1, g2, or g3) based on the clicked cell's value and neighbor interactions.

## Possible Strategies
1. Identify the glyph of the clicked cell.
2. Check the clicked cell's original value (0 or 1).
3. Apply the glyph-specific rules to update the board state.
4. Simultaneously update all affected cells using the original board state.
5. Clip at boundaries and ignore out-of-bounds neighbors.

## Retrieved Lessons
- **Glyph g3**: When clicked and the cell is 1, it flips to 0 and affects the left and right neighbors. Neighbors are toggled based on their original values.
- **Neighbor Table**: For (clicked, neighbor) = 00, 01, 10, 11, the neighbor's final value is determined by the glyph's rules.

## Execution Checklist
1. **Identify the clicked cell**: Position E (row 2, column 2) with glyph g3.
2. **Check the clicked cell's value**: Original value is 1.
3. **Apply g3 rules**: 
   - Flip the clicked cell (E) from 1 → 0.
   - Toggle left neighbor (D) and right neighbor (F).
4. **Update neighbors**:
   - D (original 1) → 0.
   - F (original 1) → 0.
5. **Simultaneously apply changes** using the original board state.
6. **Clip boundaries**: No out-of-bounds neighbors affected.

## Cautions
- Assumes the transition rules for glyphs are consistent with the provided context.
- Does not account for dynamic rule changes or environmental feedback beyond the initial state.

Current observations and environment feedback always override this skill.