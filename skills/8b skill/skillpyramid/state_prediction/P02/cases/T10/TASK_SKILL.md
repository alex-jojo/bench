# Skill: Predict Board State After Glyph g3 Click

## Purpose
Predict the board state after clicking a glyph g3 cell with a known pre-click value of 1, applying glyph-specific transition rules while preserving the original board state for simultaneous updates.

## Possible Strategies
1. Confirm the clicked cell (G) has glyph g3 and pre-click value 1
2. Apply g3's transition rule for value 1: toggle the cell to the right (H)
3. Calculate new board state using original values for all cells

## Retrieved Lessons
- Use toggle-cell for base value inversion (0 ↔ 1)
- For glyph g3 with pre-click value 1, toggle the cell to the right (H) per state-prediction-p02-h18
- Maintain original board state for simultaneous updates

## Execution Checklist
- Verify clicked cell G has glyph g3 and pre-click value 1
- Toggle cell G's value (1 → 0)
- Toggle cell H's value (0 → 1) due to g3's value 1 rule
- Keep all other cells unchanged (A=1, B=1, C=0, D=0, E=0, F=1, I=1)
- Confirm new state is 110001011

## Cautions
- Assumes consistent glyph transition rules
- Requires exact pre-click value verification
- No cascading effects from this single click