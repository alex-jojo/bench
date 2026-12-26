# Skill: Predict Board State After Glyph Click

## Purpose
Predict the next board state after clicking a cell with a specific glyph (g2) and pre-click value (0) by applying glyph-specific transition rules while preserving other cells.

## Possible Strategies
1. Confirm the clicked cell (D) is g2 glyph and pre-click value 0
2. Apply g2 transition rules for 0 state to determine neighbor changes
3. Calculate new board state by updating affected cells simultaneously using original board

## Retrieved Lessons
- Use toggle-cell for base cell toggle operation
- Apply g2 rule: when value is 0, toggle cell below (row+1, same column)
- Ensure all changes are applied simultaneously using original board state

## Execution Checklist
1. Verify clicked cell is D (row 2, column 1) with pre-click value 0
2. Confirm glyph is g2 (buttons: C, D, E)
3. Apply base toggle to cell D using toggle-cell:
   - Original value 0 → new value 1
4. Apply g2-specific rule for value 0:
   - Toggle cell below D (row 3, column 1 = G)
   - Original value 0 → new value 1
5. Keep all other cells unchanged (A=0, B=1, C=1, E=1, F=1, H=1, I=1)
6. Final state: 0 1 1 1 1 1 1 1 1 (ABCDEFGHI)

## Cautions
- Assumes consistent transition rules for g2
- Requires accurate identification of pre-click value and glyph
- All updates must use original board state for simultaneous application
- No cascading effects from this single click

Current observations and environment feedback always override this skill.