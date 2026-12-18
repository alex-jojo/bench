# Predict Board State After Clicking Glyph g3 (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply glyph-specific transition rules for g3 when the clicked cell is 1 to predict the next board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1) from the original board state.
2. Apply the transition rule for g3 when the cell is 1: toggle the clicked cell itself.
3. Simultaneously update all affected cells using the original board state before the click.

## Retrieved Lessons
- **toggle-cell**: Toggles the clicked cell's value (0 ↔ 1) as a foundational operation.
- **state-prediction-p03-h09**: For g3, no neighbor interactions are required; only the clicked cell is toggled.
- **state-prediction-p03-h20**: Confirms that g3 toggles the cell itself without neighbor modifications.

## Execution Checklist
1. **Identify Glyph and Value**: Confirm the clicked cell (E) has glyph g3 and value 1.
2. **Apply Toggle Rule**: Use the original board state to toggle the clicked cell (E) from 1 to 0.
3. **Simultaneous Update**: Ensure all changes (only E) are applied based on the original state before the click.
4. **Boundary Handling**: Verify no out-of-bounds neighbors are affected for the center cell (E).

## Cautions
- **Original State Dependency**: All updates must use the board state *before* the click.
- **No Neighbor Interactions**: Glyph g3 rules do not affect neighbors for value 1.
- **Boundary Clipping**: The center cell (E) has no out-of-bounds neighbors to affect.

Current observations and environment feedback always override this skill.