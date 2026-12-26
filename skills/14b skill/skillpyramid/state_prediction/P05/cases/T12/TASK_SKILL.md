# Predict Board State After Clicking g2 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell (button C) with value 1, using the transition rules for glyph g2.

## Possible Strategies
Apply the transition rule for g2: when clicked on 1, flip the clicked cell and its right neighbor (if valid). Use the original board state to compute changes simultaneously.

## Retrieved Lessons
- **g2-self-toggle-and-g3-right-flip**: For g2, clicking on 1 flips the clicked cell and its right neighbor if valid. This rule is consistent with observations in multiple trajectories.
- **state-prediction-p05-h16**: Confirms that clicking g2 on 1 flips the clicked cell and its right neighbor. For edge cells, only the clicked cell is updated.

## Execution Checklist
1. **Identify the clicked cell**: Button C (row 1, column 3) with glyph g2 and original value 1.
2. **Apply the g2 rule for value 1**:
   - Flip the clicked cell (C) from 1 to 0.
   - Check if the right neighbor (column 4) exists. Since it is out of bounds, no change.
3. **Update the board state** using the original values for all calculations.
4. **Clip at boundaries**: No changes beyond the board edges.

## Cautions
- Ensure all updates are based on the original board state before the click.
- Do not apply chained clicks or subsequent rules after this update.
- If the clicked cell is on the rightmost column (like C), the right neighbor is invalid and ignored.

Current observations and environment feedback always override this skill.