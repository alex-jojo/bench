# State Prediction for Instance P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 in a 3x3 grid.

## Possible Strategies
1. Identify the clicked cell's position and glyph.
2. Check the original value of the clicked cell (0 in this case).
3. Apply the g2 transition rule for value 0: flip only the clicked cell.
4. Generate the new board state using the original values and applying changes simultaneously.

## Retrieved Lessons
- **state-prediction-p09-h03**: Confirms that clicking g2 with value 0 flips only the clicked cell (F).
- **state-prediction-p09-h20**: States that clicking g2 flips self and up/left neighbors, but this is contradicted by other observations.
- **state-prediction-p09-h17**: Suggests conditional neighbor flips, but no evidence for g2=0 affecting neighbors.

## Execution Checklist
1. **Confirm the clicked cell**: Button F (row 2, column 3) with glyph g2.
2. **Check original value**: The clicked cell (F) has value 0.
3. **Apply transition rule for g2=0**: Flip only the clicked cell (F).
4. **Generate new board state**:
   - Original board: 0 1 1 | 1 1 0 | 1 0 0
   - Flip F (position 6) from 0 to 1.
   - New board: 0 1 1 | 1 1 1 | 1 0 0

## Cautions
- The rule for g2=0 is based on limited evidence from trajectory H03.
- No neighbor changes occur when g2 is clicked on 0, regardless of neighbor values.
- Ensure boundary checks are applied (no out-of-grid changes).

Current observations and environment feedback always override this skill.