# Predict Board State for P07 Benchmark

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 0 in the P07 benchmark, applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell has glyph g1
2. Verify the clicked cell's original value is 0
3. Apply transition rules for g1 when clicked=0
4. Calculate neighbor updates using original board values
5. Generate new board state with simultaneous updates

## Retrieved Lessons
- **state-prediction-p07-basic-flip**: Toggles the clicked cell without modifying neighbors
- **state-prediction-p07-h19**: Glyph-specific rules for g1/g2/g3 with neighbor interactions
- **state-prediction-p07-h05**: Neighbor update logic using original values

## Execution Checklist
1. **Confirm Glyph**: Button I has glyph g1
2. **Check Value**: Clicked cell value is 0 (original board: 010010010)
3. **Apply Rule**: For g1 with value 0, flip the cell and its diagonally up-right neighbor (if within bounds)
4. **Boundary Check**: Cell I (row 3, column 3) has no valid diagonally up-right neighbor
5. **Simultaneous Update**: Apply changes using original board state (010010010)
6. **Generate Output**: New board state with clicked cell flipped

## Cautions
- Ensure all updates use original board state values
- Avoid chained clicks by applying changes simultaneously
- Clip at board boundaries for edge cells
- Verify glyph and value before applying rules

Current observations and environment feedback always override this skill.