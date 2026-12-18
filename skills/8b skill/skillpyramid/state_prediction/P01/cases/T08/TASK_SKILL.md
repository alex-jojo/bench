# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the board state after clicking a g2 glyph cell by applying transition rules and neighbor interactions based on the original board state and clicked cell value.

## Possible Strategies
1. **Identify Glyph and Value**: Confirm the clicked cell (E) has glyph g2 and original value 1.
2. **Base Toggle Operation**: Flip the clicked cell's value using the base toggle rule.
3. **Apply Glyph-Specific Rules**: For g2, toggle the cell to the right if the original value was 1.
4. **Simultaneous Update**: Apply all changes using the original board state without chaining effects.

## Retrieved Lessons
- **toggle-clicked-cell**: Flips the clicked cell's value (0 ↔ 1) as the base operation.
- **state-prediction-p01-h14**: For g2, no additional neighbor changes beyond the base toggle.
- **state-prediction-p01-h16**: For g2, if original value was 1, toggle the cell to the right.

## Execution Checklist
- **Identify Clicked Cell**: Confirm button E (row 2, column 2) with glyph g2.
- **Check Original Value**: Verify the clicked cell's value is 1 before the click.
- **Apply Base Toggle**: Flip E from 1 to 0 using the original board state.
- **Handle Neighbor Interactions**: Since original value was 1, toggle the cell to the right (F) from 0 to 1.
- **Clip Boundaries**: Ensure no out-of-bound neighbor operations (e.g., column 3 is valid for E's right neighbor).
- **Simultaneous Update**: Apply changes to E and F using the original board state (001110110).

## Cautions
- **Boundary Handling**: If the clicked cell is at the edge (e.g., column 3), no right neighbor exists; skip toggling.
- **Original State Requirement**: All updates must use the board state before any changes.
- **No Chaining**: Neighbor interactions depend only on the original clicked cell value, not intermediate steps.

Current observations and environment feedback always override this skill.