# Predict Board State After g3 Click (Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0 in the P07 benchmark, applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and value (0)
2. Apply the g3 transition rule for value 0: flip the clicked cell itself
3. Calculate the new board state using the original values

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggles a clicked g1/g2 cell's value without modifying neighbors
- **state-prediction-p07-h10**: For g3, if value is 0, toggle only the clicked cell
- **state-prediction-p07-h19**: For g3, if value is 0, flip the cell to the left (conflicting rule, but overridden by more specific skill)

## Execution Checklist
1. **Confirm Glyph**: Verify button B has glyph g3
2. **Check Value**: Confirm clicked cell value is 0
3. **Apply Rule**: Toggle the clicked cell (B) from 0 to 1
4. **Preserve Neighbors**: Leave all adjacent cells unchanged
5. **Apply Simultaneously**: Execute changes using the original board state

## Cautions
- Assumes rule tables for g3 are available
- Requires original board state for calculations
- Conflicting rules from retrieved skills are resolved by prioritizing more specific skills
- Boundary handling: No edge effects for this operation

Current observations and environment feedback always override this skill.