# Skill: Predict Board State After Cell Click

## Purpose
Predict the next board state after clicking a cell with glyph-specific transition rules, considering the clicked cell's value before the click and applying glyph-specific neighbor modifications.

## Possible Strategies
1. Verify the clicked cell's value (0/1) from the original board state
2. Apply base toggle to the clicked cell using toggle-cell
3. Apply glyph-specific transition rules based on the original value:
   - For g1: Toggle cell below if original value was 1
   - For g2: Toggle cell right if original value was 0
   - For g3: Toggle cell right if original value was 1
4. Generate new board state using original values for simultaneous updates

## Retrieved Lessons
- Use toggle-cell for base value inversion
- Apply glyph-specific neighbor toggles based on original value
- Clip changes at board boundaries
- Apply all modifications simultaneously using original board state

## Execution Checklist
1. Confirm clicked cell (A) has glyph g1 and original value 1
2. Apply base toggle to cell A (1 → 0)
3. Since original value was 1 and glyph is g1, toggle cell below (D) from 1 → 0
4. Keep all other cells unchanged
5. Verify new state: A=0, D=0, others remain same

## Cautions
- Always use original board state for calculations
- Glyph rules vary between 0/1 values even for same glyph
- No cascading or chained interactions
- Edge cells behave like interior cells with clipping

Current observations and environment feedback always override this skill.