# Skill: Predict Board State After Glyph Click

## Purpose
Predict the next board state after a cell click by applying glyph-specific transition rules with value-dependent neighbor effects, using the original board state for simultaneous updates.

## Possible Strategies
1. Verify the clicked cell's value (0/1) and glyph type (g1/g2/g3) before transition
2. Apply base toggle to the clicked cell using toggle-cell
3. Execute glyph-specific additional toggles based on value and glyph type
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- Use toggle-cell for base value inversion
- For g1: If original value was 1, toggle cell below
- For g2: If original value was 0, toggle cell right; if 1, toggle cell right
- For g3: If original value was 1, toggle cell right
- All changes must be applied simultaneously using original state

## Execution Checklist
- Confirm clicked cell is F (row 2, column 3) with glyph g1
- Verify original value is 1 (from before:111011010)
- Apply base toggle to F: 1 → 0
- Execute g1 rule: Toggle cell below F (cell I) from 0 → 1
- Maintain all other cells at original values
- Ensure changes are applied simultaneously using original board state

## Cautions
- Same glyph may have different effects based on initial value
- Always use original board state for simultaneous updates
- Edge cells behave like interior cells with no boundary-specific effects
- No cascading or chained interactions

Current observations and environment feedback always override this skill.