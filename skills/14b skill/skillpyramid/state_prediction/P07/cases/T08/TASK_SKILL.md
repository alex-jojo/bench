# State Prediction for g3 Click on Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 1 on instance P07, applying glyph-specific transition rules

## Possible Strategies
Apply the rule from state-prediction-p07-h08: when a g3 cell is clicked and its value is 1, flip the clicked cell and the cell above it

## Retrieved Lessons
- **state-prediction-p07-h08**: Confirms that clicking a g3 cell with value 1 flips the clicked cell and the cell above it
- **self-toggle**: Provides base case for single-cell toggle, but g3 has neighbor effects

## Execution Checklist
1. Identify the clicked cell (E) and its glyph (g3)
2. Confirm the clicked cell's original value is 1
3. Locate the cell above the clicked cell (B in this case)
4. Flip both the clicked cell and the cell above using the original values
5. Construct the new board state with these changes

## Cautions
- Rules are specific to instance P07 and may not generalize
- Assumes no chained clicks or additional rules from other glyphs
- Boundary checks required for edge cells (no cell above for row 1)

Current observations and environment feedback always override this skill.