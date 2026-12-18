# Predict Board State for P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph in the P09 benchmark using transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked button's glyph and value from the board state
2. Apply the specific transition rules for the glyph based on its value
3. Calculate new values for affected cells using the original board state
4. Construct the new board state by updating only the affected cells

## Retrieved Lessons
- **g2 Transition Rule**: When clicked as 0, flip the cell itself and the left neighbor (if exists)
- **Boundary Handling**: Left neighbor for column 3 (button F) does not exist, so only flip the cell itself
- **Simultaneous Updates**: All changes must use the original board values from before the click

## Execution Checklist
1. Confirm the clicked button is F (row 2, column 3) with glyph g2
2. Verify the original value of F is 0 (from board state 011110100)
3. Apply g2 rule for 0: Flip F (0→1) and check left neighbor E (column 2)
4. Since E is 1, flip it to 0 using original values
5. Keep all other cells unchanged
6. Construct new state: 0 1 1 1 0 1 1 0 0 → 011101100

## Cautions
- Ensure using original board values for all calculations
- Verify neighbor_table_00_01_10_11 order for correct value mapping
- Handle boundary clipping correctly (no left neighbor for column 3)
- No chained clicks or delayed effects - apply all changes simultaneously

Current observations and environment feedback always override this skill.