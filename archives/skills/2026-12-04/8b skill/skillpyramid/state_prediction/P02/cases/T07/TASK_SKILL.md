# Skill: Predict Board State After Glyph Click

## Purpose
Predict the board state transition when clicking a cell with a specific glyph (g3) and pre-click value (1) using glyph-specific rules and simultaneous updates.

## Possible Strategies
1. Confirm the clicked cell's pre-click value (1) and glyph type (g3)
2. Apply base toggle to the clicked cell using toggle-cell
3. Apply glyph-specific neighbor toggles for g3 when value was 1
4. Generate new board state with simultaneous updates

## Retrieved Lessons
- **toggle-cell**: Invert clicked cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p02-h18**: For g3, if value was 1, toggle cell to the right (same row, column+1)
- **state-prediction-p02-h01**: g3 with value 1 requires right neighbor toggle
- **state-prediction-p02-h19**: Base toggle handles core inversion, glyph-specific rules apply afterward

## Execution Checklist
1. **Verify clicked cell**: Button B (row 1, column 2) with glyph g3 and pre-click value 1
2. **Apply base toggle**:
   - Original value: 1 → new value: 0 (cell B)
3. **Apply glyph-specific rule**:
   - Since g3 and original value was 1, toggle cell to the right (cell C)
   - Original value: 1 → new value: 0 (cell C)
4. **Simultaneous updates**:
   - All changes applied using original board state (011101011)
   - Neighboring cells remain unchanged
5. **Generate new state**:
   - A=0, B=0, C=0, D=1, E=0, F=1, G=0, H=1, I=1
   - Final board: 000101011

## Cautions
- Assumes consistent glyph rules for same glyphs
- Requires exact pre-click value confirmation
- No chained clicks occur
- Boundary clipping applied (cell C is within bounds)

Current observations and environment feedback always override this skill.