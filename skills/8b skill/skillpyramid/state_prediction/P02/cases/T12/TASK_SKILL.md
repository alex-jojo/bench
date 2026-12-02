# Skill: Predict Board After Glyph Click

## Purpose
Predict the board state after clicking a cell with glyph g3 when the clicked cell's value is 1, applying glyph-specific transition rules using the original board state for simultaneous updates.

## Possible Strategies
1. Confirm clicked cell G (row 3, column 1) has value 1 and glyph g3
2. Apply base toggle to invert cell value (1 → 0)
3. Apply g3-specific rule: toggle cell to the right (H) due to original value being 1
4. Apply all changes simultaneously using original board state

## Retrieved Lessons
- Use toggle-cell for base value inversion
- For g3 with value=1, toggle right neighbor (column+1)
- Maintain original board state for simultaneous updates
- Clip at boundaries (no edge-specific effects)

## Execution Checklist
- Verify clicked cell is G (row 3, column 1) with value 1
- Invert G's value from 1 to 0 using toggle-cell
- Toggle H (row 3, column 2) from 1 to 0 due to g3 value=1 rule
- Preserve other cells (A=1, B=0, C=1, D=0, E=0, F=1, I=0)
- Confirm all changes apply to original state before click

## Cautions
- Ensure no cascading effects from neighbor toggles
- Verify right neighbor exists (H is valid for G)
- Use original state for all calculations
- No additional rules observed for g3 value=0

Current observations and environment feedback always override this skill.