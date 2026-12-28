# State Transition Prediction for Glyph g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g1 cell, applying transition rules to neighbors based on original values.

## Possible Strategies
1. Identify the glyph of the clicked cell (g1).
2. Determine the clicked cell's value (0 or 1).
3. Apply the stencil-based neighbor updates using the original board state before the click.
4. Compute the new board state after applying the rules.

## Retrieved Lessons
- **Glyph g1**: When clicked, the cell flips (0→1 or 1→0). If the clicked cell is 1, the cell directly below (down neighbor) also flips.
- **Neighbor Table**: For g1, the down neighbor is affected based on the clicked cell's value.
- **Board State Calculation**: Apply changes simultaneously using the original board state.

## Execution Checklist
1. **Confirm glyph**: The clicked cell is glyph g1.
2. **Check clicked cell value**: The clicked cell (A) is 1.
3. **Apply rules**:
   - Clicked cell (A) flips from 1→0.
   - Down neighbor (D) flips from 0→1.
4. **Compute new board state**:
   - A: 0
   - B: 0
   - C: 0
   - D: 1
   - E: 1
   - F: 0
   - G: 1
   - H: 1
   - I: 0
   - Result: 000110110

## Cautions
- Ensure stencil boundaries are respected (no out-of-bound neighbors).
- Neighbor_table_00_01_10_11 must be correctly referenced for each (clicked, neighbor) pair.
- The rules apply independently of the goal and remaining clicks.