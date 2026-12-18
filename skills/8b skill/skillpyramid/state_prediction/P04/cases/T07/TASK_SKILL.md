# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph-specific transition rules, using the original board state for simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph and value
2. Apply glyph-specific transition rules using the original board state
3. Calculate new state by toggling affected cells

## Retrieved Lessons
- For g3 cells, clicking toggles the cell and all cells in the same row and column (if within bounds)
- Use original board values for all calculations
- Apply changes simultaneously without chaining or partial updates

## Execution Checklist
1. Confirm clicked cell is C (row 1, column 3) with glyph g3 and value 1
2. Apply g3 transition rule: toggle cell C and all cells in row 1 and column 3
3. Use original board state: 1 0 1 0 0 1 1 0 1
4. Calculate new values:
   - Row 1 (A, B, C): 1→0, 0→1, 1→0
   - Column 3 (C, F, I): 1→0, 1→0, 1→0
5. Final state: 0 1 0 0 0 0 1 0 0

## Cautions
- Ensure all calculations use the original board state
- Respect grid boundaries (no out-of-bounds toggles)
- Verify no chained updates or partial modifications
- This prediction assumes the g3 rule toggles entire row and column based on retrieved skill evidence