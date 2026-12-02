# Predict Board State After g3 Click (Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with pre-click value 0, applying glyph-specific transition rules while preserving other cells.

## Possible Strategies
1. **Identify Glyph and Value**: Confirm the clicked cell is g3 with value 0.
2. **Apply Transition Rule**: Toggle the clicked cell (value 0 → 1) using the original board state. No neighbor modifications are triggered for g3 when value is 0.
3. **Simultaneous Update**: Apply changes based on the original board state before the click.

## Retrieved Lessons
- **cell-toggle-rule**: Toggles a cell's value (0 ↔ 1) without affecting neighbors. Used for g3 when value is 0.
- **state-prediction-p01-h03**: For g3, value 1 triggers self and left-cell toggles. Value 0 follows the base toggle rule.
- **state-prediction-p01-h04**: Confirms boundary clipping and simultaneous updates using original state.

## Execution Checklist
1. **Verify Glyph and Value**: Confirm clicked cell is g3 with value 0 (e.g., button C in this case).
2. **Apply Toggle**: Invert the clicked cell's value (0 → 1) using the original board state. No neighbor modifications.
3. **Clip Boundaries**: Ensure no invalid cell accesses (e.g., left of column 1).
4. **Simultaneous Update**: Apply changes to all affected cells using the original board state before the click.

## Cautions
- **No Neighbor Effects**: g3 with value 0 only toggles itself; no adjacent cells are modified.
- **Boundary Handling**: If the clicked cell is on the edge (e.g., column 1), no left neighbor exists, so only the cell itself is toggled.
- **State Independence**: The toggle applies regardless of the cell's initial value (0 or 1), but rules differ based on value.

Current observations and environment feedback always override this skill.