# Predict Board State After Clicking g2 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 when the clicked value is 1, applying glyph-specific transition rules and neighbor interactions using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1)
2. Determine the transition rule for g2 when clicked as 1
3. Apply the rule to the original board state
4. Calculate neighbor updates using the neighbor_table_00_01_10_11

## Retrieved Lessons
- **toggle-cell**: Flips the clicked cell's value (0 ↔ 1) as a foundational operation.
- **state-prediction-p03-h07**: For g2, no neighbor interactions are required; only the clicked cell is toggled.
- **state-prediction-p03-h20**: Glyph-specific rules apply, with g2 having no neighbor interactions.
- **state-prediction-p03-h09**: Neighbor operations depend on glyph-specific rules, but g2 does not require them.

## Execution Checklist
1. **Identify Glyph and Value**: Confirm the clicked cell (F) has glyph g2 and value 1.
2. **Apply Toggle Operation**: Use the toggle-cell skill to flip the clicked cell's value.
3. **Preserve Original State**: Ensure all other cells remain unchanged using the original board state.
4. **Boundary Handling**: Clip at board boundaries; no out-of-bounds neighbors affect the result.

## Cautions
- Assumes the transition rule for g2 when clicked as 1 only affects the clicked cell.
- Requires the original board state to be preserved during calculations.
- No neighbor interactions are applied for g2 based on retrieved skill evidence.

Current observations and environment feedback always override this skill.