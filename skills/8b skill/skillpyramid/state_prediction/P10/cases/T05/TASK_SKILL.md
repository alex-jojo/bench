# Predict Board State After G2 Click

## Purpose
Predicts the next board state after clicking a glyph g2 button, applying glyph-specific transition rules using the original board state. This skill handles the unique behavior of g2 when the clicked cell is 0.

## Possible Strategies
1. Identify the glyph type of the clicked cell (g2)
2. Determine the transition rules for g2 based on the clicked cell value (0)
3. Apply neighbor interaction rules using the original board state
4. Compute the new board state with simultaneous updates

## Retrieved Lessons
- **toggle-clicked-cell**: Inverts the clicked cell's value (0 ↔ 1) as a foundational operation
- **state-prediction-p10-h17**: Applies glyph-specific neighbor rules with toggle reuse
- **state-prediction-p10-h20**: Uses atomic toggle for g1/g2/g3 with boundary handling
- **state-prediction-p10-h14**: Ensures no neighbor modifications unless explicitly defined

## Execution Checklist
1. **Identify Glyph**: Confirm clicked button G has glyph g2
2. **Check Value**: Verify clicked cell value is 0 (original state: 000110011)
3. **Apply Rule**: For g2 with value 0:
   - Toggle clicked cell (G) from 0 → 1
   - Flip neighbors D (row 2, column 1) and H (row 3, column 2) using original values
4. **Simultaneous Update**: Apply changes to all affected cells using original board state
5. **Boundary Handling**: Ignore non-existent neighbors (no additional changes)

## Cautions
- Assumes transition rules for g2 with value 0 require toggling the clicked cell and flipping its immediate neighbors
- Must use original board state for all calculations
- No chained updates or neighbor-dependent rules are triggered
- Verify neighbor positions (D and H) for correct application of rules

Current observations and environment feedback always override this skill.