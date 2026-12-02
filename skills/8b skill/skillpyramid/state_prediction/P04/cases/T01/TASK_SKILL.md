# Predict Board State After G3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0, applying state-dependent neighbor toggling and boundary clipping rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and value (0) from the observation
2. Identify the cell's position (row 2, column 2) and its right neighbor (row 2, column 3)
3. Apply g3 transition rule for value 0: toggle the cell and its right neighbor
4. Validate boundary conditions (right neighbor exists within 3x3 grid)
5. Calculate new board state using original values before toggling

## Retrieved Lessons
- Use unified transition rules for glyphs with state-dependent neighbor toggling and boundary clipping
- Apply changes simultaneously using the original board state
- Clip at boundaries by ignoring out-of-range neighbors

## Execution Checklist
- Verify clicked cell is g3 with value 0 (confirmed: E is g3 with value 0)
- Identify right neighbor (cell F at row 2, column 3)
- Toggle cell E (0→1) and cell F (0→1) simultaneously
- Confirm no other cells are affected (only E and F change)
- Output new board state: 001111100

## Cautions
- Transition rules vary based on clicked cell's value (0 vs 1)
- Neighboring cells may have different glyph types affecting outcome
- Boundary clipping must be applied to prevent index overflow
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.