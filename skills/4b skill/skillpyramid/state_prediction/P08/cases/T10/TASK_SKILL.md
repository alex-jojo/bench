# Predict Glyph Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph (g1/g2/g3) on a 3x3 grid, applying transition rules that flip the clicked cell's value independently of neighbors.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and its original value.
2. Apply the "cell-flip-atomic" rule to toggle the clicked cell's value (0↔1).
3. Leave all other cells unchanged, including neighbors, as per the benchmark's "no neighbor effects" rule.

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value without modifying neighbors.
- **state-prediction-p08-h17**: Confirms that glyphs g1/g2/g3 only flip the clicked cell, with no neighbor-based rules.
- **state-prediction-p08-h09**: Reinforces that neighbor_table entries for all glyphs result in no changes to neighbors.

## Execution Checklist
1. **Identify the clicked cell** (E, row 2, column 2) and its glyph (g1).
2. **Check the cell's original value** (1) before the click.
3. **Apply the cell-flip-atomic rule**: Toggle the clicked cell's value from 1 → 0.
4. **Leave all other cells unchanged**, including neighbors (D, F, B, G).
5. **Verify the new board state** matches the predicted pattern.

## Cautions
- Assumes the glyph's transition rules are consistent with the benchmark's description (no neighbor effects for g1/g2/g3).
- If the actual rules differ (e.g., neighbor-based effects), adjustments may be needed.
- The terminal reward confirms rules apply independently of the goal.

Current observations and environment feedback always override this skill.