# Skill: Predict Board State After Glyph Click

## Purpose
Predict the next board state after clicking a cell with a specific glyph (g1/g2/g3) when the pre-click value is known. Applies glyph-specific transition rules to determine neighbor cell changes.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and pre-click value (1)
2. Apply base toggle to the clicked cell using toggle-cell
3. Execute glyph-specific rules for g3: 
   - Since original value was 1, check if right neighbor exists (column+1)
   - Button I is at column 3 (rightmost), so no right neighbor
4. Apply all changes simultaneously using original board state

## Retrieved Lessons
- Use toggle-cell for base value inversion (0 ↔ 1)
- For g3, when value was 1: toggle cell to the right (if within bounds)
- Clip changes at board boundaries
- Apply all updates simultaneously using original state

## Execution Checklist
- Verify clicked cell is I (row 3, column 3) with value 1
- Apply toggle-cell to invert value from 1 → 0
- Check for right neighbor (column 4) - does not exist
- Leave all other cells unchanged
- Confirm final state uses original board values for all updates

## Cautions
- No additional toggles for g3 when value was 1 at rightmost column
- Ensure all changes are applied to original board state
- No chained interactions or partial updates
- Boundary cells behave like interior cells with clipping

Current observations and environment feedback always override this skill.