# Predict Board State After Clicking Glyph g2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g2 when the clicked cell is 1, applying glyph-specific transition rules and neighbor interactions using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1) from the original board state.
2. Apply the glyph-specific transition rule for g2, which toggles the clicked cell's value (1 → 0) without affecting neighbors.
3. Ensure all changes are applied simultaneously using the original board state before the click.

## Retrieved Lessons
- **toggle-cell**: Toggles the clicked cell's value (0 ↔ 1) as a foundational operation.
- **state-prediction-p03-h09**: For g2, no neighbor interactions are required; only the clicked cell is toggled.
- **state-prediction-p03-h07**: Confirms that g2 does not interact with neighbors, only toggles itself.

## Execution Checklist
- **Verify Glyph**: Confirm the clicked button (C) has glyph g2.
- **Check Value**: Ensure the clicked cell (C) has value 1.
- **Apply Toggle**: Toggle the clicked cell (C) from 1 to 0 using the original board state.
- **Preserve Neighbors**: Leave all other cells unchanged as no neighbor interactions are defined for g2.
- **Simultaneous Update**: Apply changes to all cells based on the original board state before the click.

## Cautions
- **Neighbor Interactions**: No neighbor changes are applied for g2, even if the clicked cell is 1.
- **Boundary Handling**: Ensure the clicked cell is within bounds; no out-of-bounds neighbors are affected.
- **Simultaneous Updates**: All changes must use the original board state to avoid chained effects.

Current observations and environment feedback always override this skill.