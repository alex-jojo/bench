# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a click by applying glyph-specific toggle rules based on the clicked cell's value and glyph.

## Possible Strategies
1. Verify the clicked cell's value (0/1) and glyph type (g1/g2/g3)
2. Apply glyph-specific transition rules using the original board state
3. Calculate the new board state by toggling affected cells

## Retrieved Lessons
- **toggle-cell-value**: Base operation for value inversion (0 ↔ 1)
- **state-prediction-p03-h20**: Glyph-specific rules for g1/g2/g3 with boundary handling
- **state-prediction-p03-h14**: Glyph-specific neighbor toggles based on value

## Execution Checklist
1. **Verify Clicked Cell**: 
   - Cell: C (row 1, column 3)
   - Glyph: g2
   - Value before click: 1

2. **Apply Glyph Rules**:
   - For **g2** with value **1**: 
     - No explicit rule exists in the trajectory data
     - Default to basic toggle operation (only the clicked cell is affected)

3. **Calculate New State**:
   - Toggle cell C (value 1 → 0)
   - Keep all other cells unchanged

4. **Final Board State**:
   - A=1, B=1, C=0, D=0, E=0, F=1, G=1, H=1, I=1
   - Resulting in: 110001111

## Cautions
- Glyph g2 with value 1 has no resolved transition rules in the provided data
- Always use the original board state for simultaneous updates
- Assume only the clicked cell is affected when rules are unresolved
Current observations and environment feedback always override this skill.