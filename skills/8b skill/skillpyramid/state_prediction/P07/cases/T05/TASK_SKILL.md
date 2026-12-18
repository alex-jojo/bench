# Predict Board State for P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g2 and value 1, applying transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1).
2. Apply g2 transition rules for value 1, which flip the diagonally down-left neighbor if within bounds.
3. Calculate neighbor updates using the original board state.
4. Construct the new board state with simultaneous updates.

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggles the clicked cell's value for g2.
- **state-prediction-p07-h03**: For g2, flip two right and one down if not in bottom row or rightmost column.
- **state-prediction-p07-h19**: For g2, flip diagonally down-left neighbor if value is 1.

## Execution Checklist
1. **Confirm Glyph**: Button A has glyph g2.
2. **Check Value**: Clicked cell value is 1.
3. **Determine Neighbor**: From A (1,1), two right and one down is cell F (row 2, column 3).
4. **Apply Rule**: Flip cell F (original value 0) to 1.
5. **Toggle Clicked Cell**: Flip cell A (original value 1) to 0.
6. **Construct New Board**: Apply changes simultaneously using original board state.

## Cautions
- Neighbor interactions depend on clicked cell's original value.
- Ensure boundary clipping: out-of-bounds neighbors are ignored.
- Use original board state for all updates to avoid chaining effects.

Current observations and environment feedback always override this skill.