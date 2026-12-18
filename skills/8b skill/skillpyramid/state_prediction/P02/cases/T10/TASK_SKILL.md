# Predict Board State for P02 (g3 Clicked as 1)

## Purpose
Calculate the board state after clicking a g3 glyph cell with value 1, applying glyph-specific transition rules while preserving other cells.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and value (1)
2. Apply the rule: toggle the clicked cell and its right neighbor
3. Use original board values for simultaneous updates
4. Clip at board boundaries for edge cells

## Retrieved Lessons
- **toggle-cell**: Flips clicked cell value (0↔1) without affecting neighbors
- **state-prediction-p02-h17**: g3 glyphs require toggling clicked cell and right neighbor when value is 1
- **state-prediction-p02-h20**: Right neighbor rule applies for g3 when clicked as 1

## Execution Checklist
- Verify clicked cell G (row 3, column 1) has value 1
- Confirm G's glyph is g3
- Toggle G's value: 1 → 0
- Toggle right neighbor H (row 3, column 2): 0 → 1
- Keep all other cells unchanged
- Apply changes simultaneously using original board state
- Clip at boundaries (no right neighbor for column 3)

## Cautions
- Assumes g3 rules are defined as toggle clicked cell and right neighbor
- Requires original board state for accurate calculation
- Boundary conditions may affect neighbor interactions
- No neighbor modifications for g3 when clicked as 0

Current observations and environment feedback always override this skill.