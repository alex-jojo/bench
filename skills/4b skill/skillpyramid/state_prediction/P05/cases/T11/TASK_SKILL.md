# State Prediction for P05-H07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a glyph-specific cell (g1) with a given initial state and value.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g1).
2. Verify the clicked cell's value (1).
3. Apply g1's transition rules for value 1: flip the clicked cell to 0 with no neighbor changes.
4. Update the board using the original state, ensuring no boundary violations.

## Retrieved Lessons
- **state-transition-rules-g1-g2-g3**: Defines glyph-specific transitions. For g1, value 1 flips the cell to 0 with no neighbor changes.
- **state-prediction-p05-h04**: Applies shared rules for consistency, ensuring neighbor updates follow glyph-specific logic.

## Execution Checklist
- Confirm the clicked cell is F (row 2, column 3) with glyph g1.
- Verify the clicked cell's original value is 1.
- Apply the rule: flip F from 1 to 0; no neighbor changes.
- Update the board state using the original values for all cells.

## Cautions
- Assume neighbor_table and stencil rules are consistent with the provided context.
- No intermediate rewards or chained clicks. Changes are applied simultaneously using the original board state.
- Ensure no boundary violations when checking neighbors (e.g., clip at edges).

Current observations and environment feedback always override this skill.