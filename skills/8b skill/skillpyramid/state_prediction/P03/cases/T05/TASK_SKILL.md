# Predict Board State After Clicking g1 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a g1 cell with value 1, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (1)
2. Apply the transition rule for g1 when clicked as 1
3. Calculate neighbor updates using original values
4. Generate the new board state

## Retrieved Lessons
- **Glyph g1 Transition Rule**: Clicking a g1 cell toggles the cell itself and the right neighbor when the cell value is 1 (based on evidence from state-prediction-p03-h09 and state-prediction-p03-h07). 
- **Neighbor Updates**: Use the original board state for all calculations. 
- **Boundary Handling**: Clip at board boundaries, skipping out-of-bounds neighbors.

## Execution Checklist
1. **Verify Glyph**: Confirm the clicked cell (B) has glyph g1.
2. **Check Value**: Confirm the clicked cell (B) has value 1.
3. **Toggle Cell**: Apply toggle-cell to the clicked cell (B), changing it from 1 to 0.
4. **Toggle Neighbor**: Toggle the right neighbor (C) from 1 to 0.
5. **Preserve Other Cells**: Leave all other cells unchanged using the original board state.

## Cautions
- Ensure neighbor updates use original values, not the updated values from the same click.
- Apply all changes simultaneously using the original board state.
- Handle boundary clipping by skipping out-of-bounds neighbors.

Current observations and environment feedback always override this skill.