# Predict Board State for P03 (g2 Click with Value 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g2 cell with value 0 in the 3x3 grid of instance P03, following established transition rules.

## Possible Strategies
1. Verify the clicked cell (F) is glyph g2 and value 0
2. Apply the known rule for g2 when value is 0: toggle only the clicked cell
3. Calculate the new board state using the original board state before the click
4. Ensure all changes are applied simultaneously using the original board state

## Retrieved Lessons
- **toggle-cell-value**: Provides the base operation for flipping cell values (0 ↔ 1)
- **state-prediction-p03-h20**: Confirms that g2 cells with value 0 only toggle themselves
- **state-prediction-p03-h14**: Reinforces that glyph-specific rules override general toggling

## Execution Checklist
- **Verify Click Context**: Confirm the clicked cell is F (row 2, column 3) with value 0
- **Apply Toggle Rule**: Use `toggle-cell-value` to flip F from 0 to 1
- **Preserve Other Cells**: Ensure all other cells (A-I) remain unchanged
- **Simultaneous Update**: Apply changes based on the original board state before the click

## Cautions
- **No Neighbor Effects**: This operation does not modify adjacent cells
- **Boundary Handling**: F is in the middle column (column 3), so no edge constraints apply
- **State Preservation**: All changes are based on the board state before the click (010010101)
- **Unresolved Cases**: If g2 with value 1 rules are needed, further observation is required

Current observations and environment feedback always override this skill.