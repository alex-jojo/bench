# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 when the clicked cell value is 0, applying value-dependent neighbor interaction rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g2) and value (0) from the observation
2. Apply g2's value-specific rules: flip cell only (no neighbor interactions)
3. Compute new state using original board values
4. Handle boundary conditions for edge cells

## Retrieved Lessons
- For g2 with value 0: flip cell only (no neighbor interactions)
- Use original board state for simultaneous updates
- Edge cells have clipped neighbors (no out-of-bounds interactions)

## Execution Checklist
- Verify clicked cell is H (row 3, column 2) with glyph g2
- Confirm original value is 0 (from board state 100000100)
- Apply rule: flip cell H from 0 → 1
- Leave all other cells unchanged
- Validate new state: 100000110

## Cautions
- Ensure rules are applied to the original board state, not the updated one
- No neighbor interactions for g2 when value is 0
- H is an edge cell with limited neighbors (only G and I)

Current observations and environment feedback always override this skill.