# Predict Board State After Clicking Glyph g3

## Purpose
Predict the board state after clicking a cell with glyph g3 when the clicked cell is 1, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (1)
2. Apply the rule for g3 when clicked cell is 1: toggle the cell and its right neighbor
3. Use the original board state for simultaneous updates
4. Clip at board boundaries (no right neighbor for column 3)

## Retrieved Lessons
- For g3 glyphs, clicking a 1 toggles the cell and its right neighbor (as per state-prediction-p02-h20)
- All changes must be applied simultaneously using the original board state (from toggle-cell and state-prediction-p02-h14)
- Boundary conditions must be respected (no right neighbor for column 3)

## Execution Checklist
- Confirm the clicked cell is G (row 3, column 1) with value 1
- Identify right neighbor H (row 3, column 2)
- Toggle G (1→0) and H (1→0) using original values
- Maintain all other cells unchanged
- Ensure no chained clicks or neighbor interactions beyond specified rules

## Cautions
- The rule for g3 when clicked as 1 explicitly requires toggling the right neighbor
- Verify boundary conditions (H is the last column, so no further neighbors)
- Always use the original board state for calculations
- No other glyphs or rules affect this specific scenario

Current observations and environment feedback always override this skill.