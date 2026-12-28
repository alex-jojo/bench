# State Prediction for Glyph g1 Click on Cell I

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g1 on cell I (row 3, column 3) with initial value 1, applying glyph-specific neighbor rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and original state (1).
2. Apply the core cell-flip operation to toggle the clicked cell's value from 1 to 0.
3. Apply glyph-specific neighbor rules for g1: flip the down neighbor (if within bounds) and right neighbor (if within bounds).
4. Clip out-of-bounds neighbors and apply changes simultaneously using the original board state.

## Retrieved Lessons
- **cell-flip-base**: Toggles the clicked cell's state (0 ↔ 1) as a base operation.
- **state-prediction-p12-h08**: Specifies that for g1, if the cell is 1, flip the down neighbor.
- **state-prediction-p12-h20**: Clarifies that g1 affects right and down neighbors, but only if within bounds.

## Execution Checklist
1. Confirm the clicked cell is I (row 3, column 3) with original value 1.
2. Toggle the clicked cell's value from 1 → 0.
3. Check neighbors:
   - Down neighbor (row 4, column 3): Out of bounds → ignore.
   - Right neighbor (row 3, column 4): Out of bounds → ignore.
4. Apply changes simultaneously using the original board state (110111011).
5. Output the updated board state.

## Cautions
- Neighbor effects depend on glyph-specific rules, which may not fully specify boundary conditions.
- Ensure no unintended state changes to non-clicked cells.
- The base flip operation (cell-flip-base) does not modify neighbors directly.
- Always use the original board state for simultaneous updates.

Current observations and environment feedback always override this skill.