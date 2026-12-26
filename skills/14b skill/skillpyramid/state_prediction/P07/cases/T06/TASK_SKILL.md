# Predict G2 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 on instance P07, applying the correct transition rules

## Possible Strategies
Apply the glyph-specific transition rules for g2, considering the clicked cell's original value (1) and its right neighbor using the original board state

## Retrieved Lessons
- From state-prediction-p07-h08: When g2 is clicked with value 1, the clicked cell flips to 0 and the right neighbor is flipped if it was 1
- From state-prediction-p07-h17: Confirmed that g2 clicks with value 1 affect the right neighbor when it is 1

## Execution Checklist
1. Identify the clicked cell (F) and its glyph (g2)
2. Confirm the original value of the clicked cell (1)
3. Flip the clicked cell to 0
4. Check the right neighbor (I) using original board state
5. If right neighbor was 1, flip it to 0
6. Leave all other cells unchanged
7. Apply changes simultaneously using original values

## Cautions
- Only applies to instance P07
- Does not account for chained clicks or repeated interactions
- Assumes no other neighbor relationships for g2 when value is 1
- Requires accurate identification of right neighbor (column +1, same row)

Current observations and environment feedback always override this skill.