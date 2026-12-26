# Board State Prediction for Instance P01

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a button with a specific glyph and value, applying glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors using the original board state, flipping values based on pre-click state and neighbor interaction tables.

## Retrieved Lessons
- **state-prediction-p01-h11**: For g3, clicking a 1 flips the cell and the neighbor in the direction away from the board edge (right if on the left edge, left if on the right edge).
- **state-prediction-p01-h18**: For g3, clicking a 1 always flips the cell and its right neighbor (if within bounds).

## Execution Checklist
1. Identify the clicked cell's glyph (g3) and its original value (1).
2. Apply the rule for g3 when clicked with value 1:
   - Flip the clicked cell (B) from 1 → 0.
   - Flip the right neighbor (C) from 0 → 1 (since column 2 is not an edge, but the rule assumes right neighbor flipping based on h18).
3. Update the board state using the original values for all calculations.
4. Ensure changes are applied simultaneously and clipped at board boundaries.

## Cautions
- Rules for middle-column cells (e.g., column 2) may not be fully tested in the data, but the right-neighbor flipping pattern from h18 is applied here.
- No chained clicks are triggered; only the clicked cell and its immediate neighbor are updated.

Current observations and environment feedback always override this skill.