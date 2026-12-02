# Predict Board State for P03 Instance

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell in a 3x3 grid with glyph-specific toggle rules, focusing on glyph g3 transitions.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and pre-click value (0)
2. Apply the g3 toggle rule: toggle the clicked cell's value (0 → 1)
3. Ensure no neighboring cells are modified for g3 (per observed patterns)
4. Compute the new board state using the original values

## Retrieved Lessons
- **toggle-cell-value**: Use this skill to flip the clicked cell's value (0 ↔ 1)
- **state-prediction-p03-h20**: For g3 cells, toggle only the clicked cell regardless of its value
- **state-prediction-p03-h14**: Glyph-specific rules apply independently of neighboring cells

## Execution Checklist
- **Verify clicked cell**: Confirm cell D (row 2, column 1) has glyph g3 and pre-click value 0
- **Apply toggle**: Use toggle-cell-value to change D from 0 to 1
- **Check boundaries**: D is not on an edge, so no boundary clipping needed
- **Preserve state**: All changes are based on the original board state (111011101)
- **Final state**: Resulting board is 111111101 (only D changes from 0 to 1)

## Cautions
- Do not modify neighboring cells for g3 (contrary to general rules)
- Ensure all changes are applied simultaneously using the original state
- This prediction assumes the observed g3 toggle pattern (only cell toggled) remains valid
- No chained clicks or additional effects are triggered

Current observations and environment feedback always override this skill.