# Predict G2 Click Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 1, applying glyph-specific neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (F) and its glyph (g2).
2. Check the clicked cell's value (1).
3. Apply g2 transition rules: flip the clicked cell and its up and left neighbors.
4. Compute the new board state based on the original state and the changes.

## Retrieved Lessons
- **state-prediction-p09-h02**: Handles g1/g2 glyph rules with neighbor modifications.
- **state-prediction-p09-h03**: Applies glyph-based rules for g2, flipping up and left neighbors when value is 1.
- **state-prediction-p09-h07**: Delegates g2 handling to base flip skill with no neighbor modifications, but overrides for specific rules.

## Execution Checklist
1. Confirm the clicked cell is F (row 2, column 3) with glyph g2.
2. Verify the clicked cell's value is 1.
3. Apply g2 transition rules:
   - Flip the clicked cell (F) from 1 → 0.
   - Flip up neighbor (C) from 0 → 1.
   - Flip left neighbor (E) from 0 → 1.
4. Update the board state using the original values before the click.
5. Ensure all changes are applied simultaneously using the original board state.

## Cautions
- Requires exact neighbor_table definitions for g2 glyph.
- Assumes rules apply independently of the goal and remaining clicks.
- Verify that boundary conditions (e.g., edge cells) are handled correctly.
- If the clicked cell is on an edge, adjust neighbor references accordingly.
- No chained clicks are triggered.