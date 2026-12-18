# Predict Board State After g3 Click (0 Value)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell with value 0, applying glyph-specific transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and value (0)
2. Apply g3 transition rules based on the clicked value
3. Calculate neighbor updates using neighbor_table_00_01_10_11
4. Generate the new board state using original values

## Retrieved Lessons
- **state-prediction-p07-h19**: For g3, if clicked cell is 0, flip the left neighbor
- **state-prediction-p07-h10**: For g3, if value is 0, toggle only itself
- **state-prediction-p07-basic-flip**: Provides atomic cell flipping for g1/g2

## Execution Checklist
1. **Confirm Glyph**: Button B has glyph g3
2. **Verify Value**: Clicked cell value is 0
3. **Apply Rule**: 
   - For g3 with value 0, flip the left neighbor (button A)
4. **Simultaneous Update**: 
   - Use original board state (000010010)
   - Flip button A (0 → 1)
5. **Final State**: 
   - New board state: 100010010

## Cautions
- Assumes neighbor_table_00_01_10_11 entries for g3 when clicked as 0
- Requires exact rule definitions not explicitly provided in context
- Boundary handling: Neighbors outside the board are ignored
- Conflicts between retrieved skills resolved by prioritizing explicit neighbor interaction rules

Current observations and environment feedback always override this skill.