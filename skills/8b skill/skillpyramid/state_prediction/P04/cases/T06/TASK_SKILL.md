# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g3 when the clicked cell is 1, using glyph-specific transition rules and the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its original value (1).
2. Apply the transition rule for g3 when the clicked cell is 1: toggle the cell and its left neighbor.
3. Calculate the new board state using the original values before the click.

## Retrieved Lessons
- **glyph-specific rules**: For g3, clicking a cell with value 1 toggles the cell and its left neighbor (as per state-prediction-p04-h18).
- **simultaneous updates**: All changes are applied using the original board state before the click.
- **boundary clipping**: Ensure no out-of-bounds operations.

## Execution Checklist
1. **Verify Glyph**: Confirm the clicked cell (E) has glyph g3.
2. **Check Value**: Confirm the clicked cell (E) has value 1.
3. **Toggle Cell**: Apply [reuse skill: flip-cell-value | when: g3 1 click | provides: cell toggle] to E.
4. **Toggle Left Neighbor**: Apply [reuse skill: flip-cell-value | when: g3 1 click | provides: cell toggle] to D (left neighbor of E).
5. **Preserve Other Cells**: Leave all other cells unchanged.
6. **Clip Boundaries**: Ensure no out-of-bounds operations (D is valid as it's in row 2, column 1).

## Cautions
- Assumes the rule for g3 when clicked on 1 is to toggle the cell and its left neighbor.
- Requires the original board state for accurate calculations.
- No evidence contradicts the inferred rule, but untested scenarios remain unresolved.

## Reuse Plan
[reuse skill: flip-cell-value | when: the workflow needs flip-cell-value | provides: Toggles the clicked cell's value (0→1 or 1→0) using a reusable flip operation]