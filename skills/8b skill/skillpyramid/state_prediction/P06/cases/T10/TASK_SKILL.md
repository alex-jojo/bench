# Predict Board State After g3 Click (Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph `g3` when the clicked cell's value is 0, following glyph-specific transition rules and neighbor interaction logic.

## Possible Strategies
1. **Identify Glyph and Value**: Confirm the clicked cell (B) has glyph `g3` and value 0.
2. **Apply g3 Transition Rules**: Use the rule for `g3` when value is 0 (flip cell only).
3. **Simultaneous Updates**: Apply changes based on the original board state before the click.
4. **Boundary Handling**: Ensure no out-of-bounds neighbor interactions.

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: For `g3` with value 0, flip the cell only; no neighbor interactions.
- **state-prediction-p06-h17**: Delegate to shared operation for glyph-specific flipping logic.
- **state-prediction-p06-h01**: Ensure simultaneous updates using the original board state.

## Execution Checklist
1. **Verify Glyph**: Button B has glyph `g3` (confirmed from layout).
2. **Confirm Value**: Clicked cell value is 0 (given in task instruction).
3. **Apply Rule**: Flip cell B from 0 → 1. No neighbor changes.
4. **Generate New State**: Original board `001110000` → new state `011110000`.

## Cautions
- Assumes `g3` with value 0 only flips the cell (no neighbor interactions).
- Requires exact original board state for simultaneous updates.
- No chained clicks or delayed effects; all changes apply at once.

Current observations and environment feedback always override this skill.