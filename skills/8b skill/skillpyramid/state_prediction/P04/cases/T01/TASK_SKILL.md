# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph g3 when the clicked cell's value is 0, using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its value (0)
2. Apply the g3 transition rule: toggle the clicked cell and all cells in its row and column (if within bounds)
3. Calculate new values for affected cells using the original board state

## Retrieved Lessons
- **g3 Transition Rule**: Clicking a g3 cell toggles the clicked cell and all cells in its row and column (if within bounds). This is inferred from observed patterns in state-prediction-p04-h12 and state-prediction-p04-h14.
- **Boundary Handling**: Clip at board boundaries - cells outside the 3x3 grid are ignored.
- **Simultaneous Updates**: All changes are applied using the original board state before the click.

## Execution Checklist
1. **Confirm Clicked Cell**: Verify the clicked cell is E (row 2, column 2) with glyph g3 and value 0
2. **Identify Affected Cells**: 
   - Row 2: D, E, F
   - Column 2: B, E, H
3. **Apply Toggle Rule**:
   - For each affected cell, flip its value (0→1 or 1→0) using the original board state
4. **Clip Boundaries**: Ensure no out-of-bounds cells are modified
5. **Finalize State**: Combine all changes to produce the new board state

## Cautions
- Assumes g3 transition rules involve row/column toggles; exact stencil may vary
- Always use the original board state for calculations
- No intermediate rewards - focus on final state prediction

Current observations and environment feedback always override this skill.