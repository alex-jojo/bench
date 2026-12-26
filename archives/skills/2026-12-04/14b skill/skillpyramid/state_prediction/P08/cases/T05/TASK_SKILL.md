# Predict Next State After g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a g3 glyph cell with value 1 on a 3x3 grid, using glyph-specific transition rules and simultaneous updates.

## Possible Strategies
1. Toggle the clicked cell's value using the `toggle-cell-value` operation.
2. Apply glyph-specific neighbor rules based on the pre-click value (1 in this case).
3. Update all changes simultaneously using the original board state.
4. Clip changes at board boundaries (e.g., no cell to the right of column 3).

## Retrieved Lessons
- **toggle-cell-value**: Inverts the clicked cell's value (0 ↔ 1) as a base operation.
- **state-prediction-p08-h18**: For g3 cells with value 1, toggle the cell to the right (if within bounds).
- **state-prediction-p08-h17**: Ensure changes are applied simultaneously using the original board state and clip at boundaries.

## Execution Checklist
1. **Identify clicked cell**: Button H (row 3, column 2), glyph g3, value 1.
2. **Toggle clicked cell**: Use `toggle-cell-value` to invert H from 1 → 0.
3. **Apply g3 rule for value 1**: Toggle the cell to the right (I) from 1 → 0.
4. **Simultaneous update**: Use original board state (H=1, I=1) to ensure both H and I are updated to 0.
5. **Clip at boundaries**: I is the rightmost cell (column 3), so no further right neighbor exists.
6. **Final board state**: All other cells remain unchanged (111000000).

## Cautions
- Transition rules for g3 depend on pre-click value (1 in this case). No evidence for g3 with value 0.
- Do not trigger chained clicks or apply rules to cells outside the 3x3 grid.
- Always use the original board state for simultaneous updates.

Current observations and environment feedback always override this skill.