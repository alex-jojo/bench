# Predict Board State for g1 Click (Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0, applying the glyph-specific transition rules using the original board state.

## Possible Strategies
1. Confirm the clicked cell (B) has glyph g1 and value 0
2. Apply the g1 transition rule: toggle the clicked cell and its down neighbor
3. Compute new values for affected cells using the original board state
4. Generate the final board state string

## Retrieved Lessons
- **toggle-clicked-cell**: Provides the base operation for toggling the clicked cell's value
- **state-prediction-p11-h16**: Specifies that g1 glyphs only toggle the clicked cell when value is 1, but this skill handles value 0 cases
- **state-prediction-p11-h09**: Demonstrates how to apply glyph-specific rules using the original board state

## Execution Checklist
1. **Verify Clicked Cell**: Confirm the clicked cell is B (row 1, column 2) with glyph g1 and value 0
2. **Apply Transition Rule**: 
   - Toggle the clicked cell (B) from 0 → 1
   - Toggle the down neighbor (E) from 0 → 1
3. **Preserve Other Cells**: Keep all other cells unchanged
4. **Generate Output**: Format the new board state as a 9-character string in ABCDEFGHI order

## Cautions
- Ensure all updates use the original board state values
- Do not apply chained clicks or modify cells outside the 3x3 grid
- Verify the down neighbor (E) exists within the grid boundaries
- The rule for g1 with value 0 explicitly toggles both the clicked cell and its down neighbor

Current observations and environment feedback always override this skill.