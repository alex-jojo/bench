# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 in a 3x3 grid following glyph-specific transition rules

## Possible Strategies
Apply the toggle-cell-value operation to the clicked g2 cell (0 → 1) and additionally toggle the cell to the right (if within bounds) based on observed patterns in state-prediction-p08-h17

## Retrieved Lessons
- **toggle-cell-value**: Core mechanism for value manipulation (0 ↔ 1)
- **state-prediction-p08-h17**: Confirms g2 cells with value 0 trigger both self-toggle and right-neighbor toggle
- **state-prediction-p08-h02**: Confirms base toggle rule for all glyphs but doesn't address neighbor changes

## Execution Checklist
1. Confirm the clicked cell (G) has value 0
2. Apply [reuse skill: toggle-cell-value | when: cell is clicked | provides: invert cell value] to G (0 → 1)
3. Identify the cell to the right of G (H, column 2, row 3)
4. Apply [reuse skill: toggle-cell-value | when: cell is clicked | provides: invert cell value] to H (1 → 0)
5. Leave all other cells unchanged
6. Combine results to form new board state

## Cautions
- Assumes no chained clicks or additional effects beyond explicitly defined rules
- Depends on simultaneous state updates using original board values
- Neighbor changes are only defined for g2 when value is 0 (not tested for 1)
- Boundary clipping applies (no right neighbor for column 3)

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: toggle-cell-value | when: the workflow needs toggle-cell-value | provides: Toggle the clicked cell's value between 0 and 1]