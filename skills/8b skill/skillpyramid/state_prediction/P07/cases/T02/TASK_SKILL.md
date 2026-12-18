# Predict Board State for P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (0)
2. Apply transition rules for g2 when clicked as 0
3. Calculate new board state with simultaneous updates

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggles g1/g2 cells without neighbor changes
- **state-prediction-p07-h03**: For g2, flip two right and one down when not in bottom row/rightmost column
- **state-prediction-p07-h19**: g2 rules require value-specific neighbor interactions

## Execution Checklist
1. **Identify Glyph**: Confirm clicked cell A has glyph g2
2. **Check Value**: Verify clicked cell value is 0
3. **Apply Rule**: 
   - Since cell A (row 1, column 1) is not in bottom row or rightmost column:
     - Flip two right (column 3) and one down (row 2) → target cell F
4. **Simultaneous Updates**: 
   - Flip clicked cell A (0 → 1)
   - Flip target cell F (0 → 1)
5. **Boundary Handling**: Ensure no out-of-bounds modifications

## Cautions
- Assumes g2 rules apply to 0 value as per transition rules
- Confirms neighbor interactions are applied using original board state
- No chained clicks or delayed effects

Current observations and environment feedback always override this skill.