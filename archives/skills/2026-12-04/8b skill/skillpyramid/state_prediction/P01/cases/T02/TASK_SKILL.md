# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 by applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g2) and value (1) from the initial observation
2. Apply the transition rule for g2 cells with value 1: toggle the clicked cell and its right neighbor
3. Calculate the new state using the original board state for simultaneous updates

## Retrieved Lessons
- **g2 Transition Rule**: When a g2 cell with value 1 is clicked, toggle the cell and its right neighbor (confirmed by evidence in the trajectory)
- **Simultaneous Updates**: All changes must be calculated using the original board state before the click
- **Boundary Handling**: Right neighbor exists for column 1 (cell G has neighbor H)

## Execution Checklist
- **Verify Glyph**: Confirm the clicked cell (G) has glyph g2
- **Check Value**: Confirm the cell's value is 1 before the click
- **Apply Rule**: 
  - Toggle cell G (value 1 → 0)
  - Toggle right neighbor H (value 1 → 0)
- **Preserve Other Cells**: Ensure all cells except G and H remain unchanged
- **Format Output**: Present the new board state as a 9-character string

## Cautions
- Assumes the transition rule for g2 cells with value 1 involves toggling the cell and its right neighbor
- Requires using the original board state for all calculations
- No evidence confirms behavior for edge cases beyond the provided trajectory

Current observations and environment feedback always override this skill.