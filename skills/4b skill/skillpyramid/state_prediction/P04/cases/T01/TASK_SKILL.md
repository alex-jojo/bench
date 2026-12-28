# Predict Board After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g3, applying transition rules based on the clicked cell's value and glyph.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply the glyph-specific rules for neighbor interactions.
3. Update the board state using the original values before the click.

## Retrieved Lessons
- **Glyph g3**: When clicked and the cell is 0, flip the cell to 1 and toggle the left and right neighbors.
- **Neighbor interactions**: Use the original board state to determine neighbor changes.

## Execution Checklist
1. **Identify the clicked cell**: E (row 2, column 2) with glyph g3 and original value 0.
2. **Apply glyph g3 rule**: 
   - Clicked cell (E) flips from 0 → 1.
   - Left neighbor (D) toggles from 1 → 0.
   - Right neighbor (F) toggles from 0 → 1.
3. **Update board state** using original values:
   - Original board: A B C D E F G H I → 0 0 1 1 0 0 1 0 0.
   - After click: D becomes 0, F becomes 1, E becomes 1.
   - New board: 0 0 1 0 1 1 1 0 0.

## Cautions
- Ensure the clicked cell's value is checked before applying transitions.
- Clip neighbors at board boundaries.
- Use original board state for all updates.
- Verify that neighbor toggles align with the glyph's defined stencil (left and right for g3).