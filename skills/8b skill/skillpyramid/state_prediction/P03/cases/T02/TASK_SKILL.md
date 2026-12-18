# Predict Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-specific cell using transition rules and the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Determine neighbor relationships based on grid position
3. Apply glyph transition rules using original board state
4. Compute new board state with simultaneous updates

## Retrieved Lessons
- **Glyph g2 Transition Rule**: Clicking a g2 cell toggles its value (0 ↔ 1). No neighbor interactions observed in provided trajectory.
- **Simultaneous Updates**: Apply changes to all cells based on the original board state before the click.
- **Boundary Handling**: Clip at board boundaries and keep every other cell unchanged.

## Execution Checklist
1. **Identify Glyph**: Button F has glyph g2.
2. **Pre-click Value**: The clicked cell value is 1.
3. **Apply Toggle**: Flip the clicked cell's value (1 → 0).
4. **Boundary Check**: Button F is at row 2, column 3. Down_right neighbor would be out of bounds.
5. **Compute New State**: Update only the clicked cell using original board state.

## Cautions
- Ensure rules use original board state for neighbor values.
- Verify g2's 1-click behavior differs from 0-click (no neighbor interactions observed).
- Clip at board boundaries when determining affected cells.

Current observations and environment feedback always override this skill.