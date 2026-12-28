# Predict G2 Click on Cell D

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g2 on cell D (row 2, column 1) with initial value 0.

## Possible Strategies
1. Identify the glyph (g2) and its current value (0).
2. Apply the transition rule for g2: flip the clicked cell (0→1) without affecting neighbors.
3. Update the board state using the original values before the click.

## Retrieved Lessons
- **Glyph g2**: Clicking flips the cell (0→1 or 1→0) without affecting neighbors (state-prediction-p02-h12, state-prediction-p02-h15).
- **Neighbor handling**: No changes to adjacent cells (state-prediction-p02-h07).

## Execution Checklist
- **Confirm glyph**: Cell D is g2.
- **Check value**: D is 0.
- **Apply rule**: Flip D to 1.
- **No neighbor changes**: Leave A, B, C, E, F, G, H, I unchanged.

## Cautions
- Ensure no boundary effects or stencil rules override the g2 rule.
- Verify that the board state is updated simultaneously using the original values.

Current observations and environment feedback always override this skill.