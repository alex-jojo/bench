# Predict Board After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph when the clicked cell is 1, using transition rules and original board values.

## Possible Strategies
1. Confirm the clicked cell's glyph (g2) and value (1) from the observation.
2. Apply the g2 transition rule: flip the clicked cell only.
3. Compute the new board state by updating the clicked cell while keeping others unchanged.

## Retrieved Lessons
- **glyph-transition-rules-p09**: For g2, clicking a 1 flips only the clicked cell. No neighbor interactions occur.

## Execution Checklist
- Verify the clicked cell (C) has glyph g2 and value 1.
- Update cell C from 1 to 0.
- Maintain all other cells unchanged.
- Output the new board state as 100111001.

## Cautions
- Assumes the rule for g2 (1 → flip self only) is correctly applied.
- No neighbor interactions occur for this case.
- Requires the original board state (101111001) for accurate computation.

Current observations and environment feedback always override this skill.