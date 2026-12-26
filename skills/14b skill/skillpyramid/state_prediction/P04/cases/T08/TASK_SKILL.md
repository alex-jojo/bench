# Board State Prediction for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with a specific glyph (g1, g2, or g3) in a 3x3 grid, based on observed transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on the original board state and clicked cell value. Rules vary depending on the glyph and the original value (0 or 1) of the clicked cell.

## Retrieved Lessons
- **state-prediction-p04-h08**: Confirms that clicking g2 when it is 1 affects the clicked cell and its right/down-left neighbors, but no data for g2 on 0.
- **state-prediction-p04-h11**: Provides explicit rule for g2 on 0 - flip the clicked cell and its right neighbor.
- **state-prediction-p04-h20**: Reinforces the rule for g2 on 0 - flip self and right neighbor (if in bounds).

## Execution Checklist
1. Identify the clicked cell's glyph (g2 for button B) and its original value (0).
2. Retrieve the transition rule for g2 when clicked on 0: flip the clicked cell and its right neighbor.
3. Locate the clicked cell (B) at position (row 1, column 2) and its right neighbor (C at column 3).
4. Apply the rule to the original board state: 
   - Toggle B (0 → 1)
   - Toggle C (1 → 0)
   - Leave all other cells unchanged.
5. Generate the new board state using the original values for all calculations.

## Cautions
- Rules for untested scenarios (e.g., g2 on 1) are unknown and should not be assumed.
- Neighbor updates depend on original values and are clipped at board boundaries (e.g., no right neighbor for column 3).

Current observations and environment feedback always override this skill.