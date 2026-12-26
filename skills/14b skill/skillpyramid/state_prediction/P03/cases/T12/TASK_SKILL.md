# State Prediction for g2 Click on 3x3 Grid

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph on a 3x3 grid, following transition rules that flip only the clicked cell regardless of its value.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and its pre-click value (1 in this case)
2. Apply the confirmed rule for g2: flip only the clicked cell
3. Update the board state using original values before the click
4. Clip changes at board boundaries (not needed here as C is within bounds)

## Retrieved Lessons
- From state-prediction-p03-h04: g2 always flips only the clicked cell regardless of value (0 or 1)
- From state-prediction-p03-h15: g2 flips only the clicked cell (confirmed with multiple examples)
- From state-prediction-p03-h03: g2 toggles its value without affecting neighbors
- From state-prediction-p03-h08: g2 rules are unknown but other skills confirm single-cell flip

## Execution Checklist
1. Confirm the clicked cell is C (row 1, column 3) with glyph g2
2. Verify the pre-click value is 1 (from input: "Board before click: 001010001")
3. Apply the g2 rule: flip only the clicked cell (C) from 1 → 0
4. Maintain all other cells at their original values
5. Construct the new board state using original values before the click

## Cautions
- No neighbor cells are affected for g2 clicks (contrary to some conflicting rules in other skills)
- Always use original board values for simultaneous updates
- Boundary clipping not needed here but should be applied if neighbors were affected

Current observations and environment feedback always override this skill.