# Predict Board After Clicking g1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph on a 0-value cell, applying neighbor transitions based on the glyph's rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and original value (0)
2. Apply g1 transition rules: flip the clicked cell's value (0→1) and leave neighbors unchanged
3. Use the original board state for all calculations
4. Generate the new board state by applying the flip to the clicked cell

## Retrieved Lessons
- cell-flip-operation: Handles glyph-specific transitions (g1/g2/g3)
- state-prediction-p10-h09: Defines g1/g2/g3 rules (g1 has no neighbor effects)
- state-prediction-p10-h11: Button click transition logic (delegates to cell-flip-operation)

## Execution Checklist
1. Confirm the clicked cell is D (row 2, column 1) with glyph g1
2. Check the cell's original value is 0
3. Apply g1 transition rules:
   - Flip the clicked cell's value from 0→1
   - No neighbor effects (stencil is self)
4. Update the board using the original state before the click
5. Verify the new board state is 101111110

## Cautions
- Rules apply independently of the goal
- Always use the original board state for calculations
- No chained clicks are triggered
- For g1, ensure no neighbor changes are applied
- If the glyph is unknown, use the default rules from cell-flip-operation