# Predict Board State After G2 Click

## Purpose
Calculates the next board state after clicking a g2 glyph button with value 0 by applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and confirm its value is 0
2. Apply the g2 transition rule for clicked=0 using the original board state
3. Calculate new values for the clicked cell and affected neighbors
4. Preserve all other cells unchanged

## Retrieved Lessons
- Use the toggle-clicked-cell operation for value inversion
- Apply glyph-specific neighbor rules based on original values
- Clip at board boundaries when accessing neighbors
- Maintain simultaneous updates using the original board state

## Execution Checklist
1. Confirm clicked cell is G (row 3, column 1) with glyph g2
2. Verify clicked cell value is 0 (as provided)
3. Identify affected neighbors for g2 when clicked=0:
   - For g2 clicked=0: flip self, flip up, flip down, flip left
4. Use original board state (010011011) to determine neighbor values:
   - Up: F (value 1)
   - Down: None (boundary)
   - Left: D (value 0)
   - Right: H (value 1)
5. Apply transition rule for g2 clicked=0:
   - Clicked cell (G): 0 → 1
   - Up neighbor (F): 1 → 0
   - Left neighbor (D): 0 → 1
   - Right neighbor (H): 1 → 0
6. Preserve all other cells unchanged
7. Construct new board state with updates

## Cautions
- Ensure all calculations use the original board state
- Handle boundary conditions by ignoring non-existent neighbors
- Verify the clicked value is 0 before applying rules
- Do not trigger chained updates or neighbor-dependent rules

Current observations and environment feedback always override this skill.