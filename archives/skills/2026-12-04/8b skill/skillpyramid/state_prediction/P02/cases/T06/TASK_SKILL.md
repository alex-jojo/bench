# Skill: Predict Board State After Glyph Click

## Purpose
Predict the board state after clicking a cell with a specific glyph (g1/g2/g3) and pre-click value (0/1), applying glyph-specific transition rules to the original board state.

## Possible Strategies
1. Verify the clicked cell's pre-click value (0/1) and glyph type
2. Apply base toggle to the clicked cell using toggle-cell
3. Execute glyph-specific neighbor toggles based on original value
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell**: Provides baseline cell value inversion (0 ↔ 1)
- **state-prediction-p02-h18**: Defines glyph-specific neighbor toggles for g2 (original value 1 → toggle right)
- **state-prediction-p02-h10**: Confirms glyph-specific rules override base toggles
- **state-prediction-p02-h01**: Emphasizes original value determines neighbor interactions

## Execution Checklist
1. **Verify Pre-Click Value**: Confirm clicked cell (C) has value 1
2. **Base Toggle**: Apply toggle-cell to invert C's value from 1 → 0
3. **Glyph-Specific Rule**: For g2 with original value 1, toggle cell to the right (D)
   - Column 3 (C) → right is column 4 (invalid, clip at boundary)
4. **Simultaneous Update**: Apply all changes using original board state "111100111"
5. **Final State**: 
   - A=1, B=1, C=0, D=1, E=0, F=0, G=1, H=1, I=1
   - Resulting board: 110100111

## Cautions
- Neighbor toggles depend on original value, not the toggled value
- Clip changes at board boundaries (no wrap-around)
- All updates must use the original board state as reference
- Glyph-specific rules override base toggle behavior

Current observations and environment feedback always override this skill.