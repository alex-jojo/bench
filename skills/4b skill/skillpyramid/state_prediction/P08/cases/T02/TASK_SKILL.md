# Predict Glyph Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a glyph click by applying transition rules based on the clicked cell's value and glyph type.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Apply the glyph's transition rules to the board state.
3. Compute the final board state after all updates.

## Retrieved Lessons
- **cell-flip-atomic**: Flips the clicked cell's value (0↔1) without modifying neighboring cells.
- **state-prediction-p08-h20**: Applies glyph-specific transitions using the cell-flip-atomic skill.
- **state-prediction-p08-h09**: Ensures no neighbor changes for glyphs g1/g2/g3.

## Execution Checklist
1. **Identify the clicked cell** (B) and its glyph (g1).
2. **Check the cell's original value** (0).
3. **Apply the cell-flip-atomic rule**: Flip the clicked cell's value to 1.
4. **Leave all other cells unchanged**, including neighbors.
5. **Verify the final board state** matches the expected outcome.

## Cautions
- Assumes the neighbor_table_00_01_10_11 is correctly applied.
- Requires knowledge of the stencil for the glyph (no neighbors affected for g1/g2/g3).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.