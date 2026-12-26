# Predict G2 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph (button H) with a known pre-click value (0) in instance P07

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and its original value (0)
2. Apply the g2 transition rule for value 0: flip only the clicked cell
3. Verify that no neighbors are affected based on the rule table

## Retrieved Lessons
- From **state-prediction-p07-h08**: When a g2 cell is clicked and its value is 0, it flips to 1 and no neighbors are affected
- From **state-prediction-p07-h17**: Confirmed that g2 clicks on 0 only affect the clicked cell
- From **self-toggle**: General pattern of single-cell toggling when no neighbor interactions are specified

## Execution Checklist
1. Confirm the clicked cell is H (row 3, column 2) with value 0
2. Apply the g2 rule for 0: flip H from 0 → 1
3. Leave all other cells unchanged (no neighbor updates required)
4. Generate new board state string with only H changed

## Cautions
- This rule applies only to g2 glyphs and pre-click value 0
- The rule explicitly states no neighbor effects for g2 when clicked on 0
- Do not assume any neighbor interactions unless specified in the rule table

Current observations and environment feedback always override this skill.