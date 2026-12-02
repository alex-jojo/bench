# Skill: Predict Board State After Cell Click

## Purpose
Predict the board state transition when clicking a cell with a specific glyph and value, applying glyph-specific rules to determine neighbor modifications.

## Possible Strategies
1. Identify the clicked cell's glyph (g1/g2/g3) and value (0/1) from the original board state
2. Apply base value inversion using toggle-cell for the clicked cell
3. Execute glyph-specific neighbor modifications based on the original value:
   - For g1 with value 1: Toggle cell directly below (row+1, same column)
   - For g2 with value 0: Toggle cell to the right (same row, column+1)
   - For g3 with value 1: Toggle cell to the right (same row, column+1)
4. Apply all changes simultaneously using the original board state as reference

## Retrieved Lessons
- **toggle-cell**: Base value inversion (0 ↔ 1) for any clicked cell
- **state-prediction-p02-h18**: Glyph-specific rules for g1 (value 1 → toggle below), g2 (value 0 → toggle right), g3 (value 1 → toggle right)
- **state-prediction-p02-h10**: No additional toggles for g1 when value is 0, no rules for g2/g3

## Execution Checklist
1. Confirm clicked cell is F (row 2, column 3) with value 1 and glyph g1
2. Apply base toggle to cell F: 1 → 0
3. Execute g1 rule for value 1: Toggle cell below (I, row 3, column 3) from 1 → 0
4. Keep all other cells unchanged (A=1, B=1, C=0, D=1, E=0, G=0, H=1)
5. Validate new state: 110100010

## Cautions
- Ensure all modifications use the original board state as reference
- Clip at board boundaries (no action for edge cells with no neighbors)
- No cascading effects - only direct neighbor modifications
- Verify the clicked cell's value was 1 before applying g1-specific rules

Current observations and environment feedback always override this skill.