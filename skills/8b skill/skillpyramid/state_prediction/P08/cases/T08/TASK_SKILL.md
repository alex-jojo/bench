# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g1 when the clicked cell is 0, following the transition rules for the benchmark.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply the transition rule for g1 when the clicked cell is 0
3. Calculate new values for the clicked cell and affected neighbors using the original board state
4. Apply all changes simultaneously using the original board values

## Retrieved Lessons
- **toggle-cell-value**: Toggles the clicked cell's value (0↔1) without affecting neighbors
- **state-prediction-p08-h14**: For g1, if original value is 0, toggle the cell directly below
- **state-prediction-p08-h16**: Clicking g1 toggles the cell itself; neighbor toggles depend on original value

## Execution Checklist
1. **Verify Clicked Cell**: Confirm the clicked cell is E (row 2, column 2) with glyph g1 and value 0
2. **Apply Transition Rule**: 
   - Toggle the clicked cell (E) from 0 to 1
   - Toggle the cell directly below (F) from 1 to 0
3. **Preserve Other Cells**: Keep all other cells (A, B, C, D, G, H, I) unchanged
4. **Apply Simultaneously**: Use the original board state for all updates

## Cautions
- Assumes the rule for g1 with value 0 includes toggling the cell directly below
- Respects board boundaries (no changes for out-of-bound neighbors)
- Requires the original board state for accurate simultaneous updates
- Conflicts in retrieved skills resolved by prioritizing explicit neighbor interaction rules for g1 when value is 0

Current observations and environment feedback always override this skill.