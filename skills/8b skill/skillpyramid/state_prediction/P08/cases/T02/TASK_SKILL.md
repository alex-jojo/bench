# Predict Board State for P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g1 when the clicked cell's value is 0, following the transition rules.

## Possible Strategies
1. Confirm the clicked cell (B) has value 0
2. Apply g1 glyph transition rule for 0 value:
   - Toggle the clicked cell's value (0 → 1)
   - Do not toggle neighboring cells (since original value was 0)
3. Calculate new board state with simultaneous updates using original board state

## Retrieved Lessons
- **toggle-cell-value**: Inverts clicked cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p08-h15**: For glyph g1, adjacent cells are only toggled if original value was 1
- **state-prediction-p08-h02**: Provides canonical cell value inversion as base operation

## Execution Checklist
- Verify clicked cell B has value 0 (confirmed by "Board before click: 000111010")
- Apply base toggle operation to cell B (0 → 1)
- Leave all other cells unchanged
- Ensure no neighboring cells are modified (original value was 0)
- Confirm final state uses original board for simultaneous updates

## Cautions
- Transition rules differ based on pre-click value even for same glyph
- All updates must use original board state (000111010)
- Neighboring cell interactions vary with pre-click value
- Do not trigger chained clicks or modify out-of-bounds cells

Current observations and environment feedback always override this skill.