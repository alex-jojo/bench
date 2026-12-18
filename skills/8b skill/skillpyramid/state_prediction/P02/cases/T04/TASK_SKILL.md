# Predict Board State for P02 (g1 Click on 1)

## Purpose
Predict the board state after clicking a cell with glyph g1 that has value 1, applying the defined transition rules while preserving other cells.

## Possible Strategies
1. Confirm the clicked cell (F) has glyph g1 and value 1
2. Apply g1 rule for clicked=1: toggle cell itself and right neighbor (if exists)
3. Clip at board boundaries (no right neighbor for column 3)
4. Update only the affected cell using original board state

## Retrieved Lessons
- Use toggle-cell for value inversion (0↔1)
- For g1 clicked=1: toggle cell and right neighbor
- Clip at boundaries - no right neighbor for column 3
- Apply changes simultaneously using original state

## Execution Checklist
- Verify clicked cell F has value 1 and glyph g1
- Check column 3 has no right neighbor
- Toggle cell F from 1 to 0
- Leave all other cells unchanged
- Confirm new state: 110100011

## Cautions
- Do not toggle neighbors for column 3 cells
- Ensure all changes use original board values
- No chained clicks or boundary extrapolation
- g1 rules differ from g2/g3 glyphs

Current observations and environment feedback always override this skill.