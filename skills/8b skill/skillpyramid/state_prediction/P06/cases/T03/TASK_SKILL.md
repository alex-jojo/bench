# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g3 and value 1, applying glyph-specific transition rules.

## Possible Strategies
1. **Identify Glyph**: Confirm the clicked cell (F) has glyph g3.
2. **Check Value**: Verify the clicked cell's value is 1.
3. **Apply g3 Rules**: For g3 with value 1, flip the clicked cell only (no neighbor interactions).
4. **Simultaneous Update**: Apply changes using the original board state before the click.

## Retrieved Lessons
- **Glyph-Specific Rules**: g3 with value 1 triggers flipping the clicked cell only (no neighbor interactions).
- **Simultaneous Updates**: All changes are based on the original board state before the click.
- **Boundary Handling**: Edge cells have no out-of-bounds neighbors, so no adjustments needed.

## Execution Checklist
- **Input Validation**: Ensure the clicked cell is F (glyph g3) with value 1.
- **Rule Application**: Flip cell F (from 1 to 0) only.
- **State Calculation**: Update the board state using the original values for all cells.

## Cautions
- **No Neighbor Interactions**: g3 with value 1 does not affect adjacent cells.
- **Original State Dependency**: Always use the board state before the click for calculations.
- **No Chained Clicks**: Updates are applied simultaneously, not incrementally.

Current observations and environment feedback always override this skill.