# State Transition Prediction for Glyph g2 (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 cell with value 1, applying glyph-specific neighbor rules and cell flips.

## Possible Strategies
1. Identify the glyph g2 cell (button C in this case).
2. Check the clicked cell's original value (1 in this case).
3. Apply glyph-specific rules: for g2, flipping a 1 to 0 with no neighbor changes.
4. Update the board state using the original values of all cells.

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines that clicking a g2 cell with value 1 flips it to 0 with no neighbor changes.
- **state-prediction-p05-h04**: Emphasizes simultaneous updates using original board states and neighbor stencil application.

## Execution Checklist
- **Locate button C**: Confirm it has glyph g2.
- **Check clicked cell value**: Confirm it is 1.
- **Apply g2 rules for value 1**: Flip cell C to 0, no neighbor changes.
- **Update board state**: Use original values (111000100) to compute new state (110000100).

## Cautions
- Assumes no neighbor effects for g2 when cell is 1.
- Verifies no boundary violations or chained clicks.
- Uses original board state for simultaneous updates.