# Glyph State Conditional Toggle for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell (value 1) on instance P02, applying glyph-specific neighbor effects and simultaneous updates.

## Possible Strategies
Apply the glyph-state-conditional-toggle logic for g1: toggle the clicked cell and, if its original value was 1, toggle the cell directly below (same column, next row). All changes occur simultaneously using the original board state.

## Retrieved Lessons
- **glyph-state-conditional-toggle**: For g1, if original value is 1, toggle the cell below (if in bounds).
- **state-prediction-p02-h15**: Confirmed g1 toggles itself and applies neighbor effects based on original value.
- **state-prediction-p02-h03**: Validated that g1 toggles the cell below when original value is 1 (e.g., clicking A toggled D).

## Execution Checklist
1. **Identify clicked cell**: F (row 2, column 3) with value 1.
2. **Toggle clicked cell**: F (1 → 0).
3. **Check for neighbor effects**: Since original value was 1, toggle cell below F (I at row 3, column 3).
4. **Clip at boundaries**: I is within bounds (row 3, column 3), so toggle I (1 → 0).
5. **Apply changes simultaneously**: Use original board state for all calculations.

## Cautions
- Only toggle the cell below for g1 when original value was 1.
- Do not trigger chained clicks or apply changes incrementally.
- Ensure all updates are based on the original board state before the click.

Current observations and environment feedback always override this skill.