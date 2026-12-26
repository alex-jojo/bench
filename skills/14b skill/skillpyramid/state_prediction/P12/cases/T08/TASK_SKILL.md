# State Prediction for g2 Click on 0-Value Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 in instance P12, applying glyph-specific neighbor rules.

## Possible Strategies
1. Identify the clicked cell (E) and confirm its glyph (g2) and pre-click value (0)
2. Apply the universal cell-value-flip operation to toggle the clicked cell
3. Use glyph-specific rules for g2 on 0-value cells to determine neighbor updates
4. Enforce boundary clipping and simultaneous updates using the original board state

## Retrieved Lessons
- **cell-value-flip**: Always toggle the clicked cell's value first (0→1)
- **state-prediction-p12-h09**: For g2 on 0, flip up and right neighbors if they exist
- **state-prediction-p12-h08**: Confirms g2 on 0 flips clicked cell and up neighbor (B)

## Execution Checklist
1. Confirm the clicked cell is E (row 2, column 2) with glyph g2
2. Verify pre-click value is 0 (original board: 010000011)
3. Apply cell-value-flip to toggle E from 0→1
4. Identify affected neighbors:
   - Up neighbor: B (row 1, column 2) = 1
   - Right neighbor: F (row 2, column 3) = 0
5. Flip up neighbor (B) from 1→0 using original value
6. Flip right neighbor (F) from 0→1 using original value
7. Leave all other cells unchanged (A, C, D, G, H, I)
8. Combine results to form new board state

## Cautions
- Only apply neighbor flips based on original pre-click values
- Boundary clipping: No changes beyond board edges
- No chained reactions or recursive clicks
- Rules for g2 on 1-value cells are unresolved and not applicable here

Current observations and environment feedback always override this skill.