# Predict Board State After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 0, applying value-dependent neighbor interaction rules on a 3x3 grid.

## Possible Strategies
1. Confirm the clicked cell (F) has glyph g1 and value 0
2. Apply g1 transition rules for value 0: flip itself and down-right neighbor
3. Handle boundary conditions for out-of-bounds neighbors
4. Compute new state using original board values

## Retrieved Lessons
- g1 value 0: Flip itself and down-right neighbor (if exists)
- g1 value 1: Flip itself and right neighbor (if exists)
- All changes are applied simultaneously using original board values
- Boundary cells ignore non-existent neighbors

## Execution Checklist
- Verify clicked cell F has value 0 (confirmed)
- Identify affected cells: F (itself) and down-right neighbor (non-existent)
- Flip cell F from 0 to 1
- Leave all other cells unchanged
- Combine results to form new board state

## Cautions
- No chaining or sequential updates - all changes are simultaneous
- Neighbor interactions depend on clicked cell's original value
- Boundary cells require explicit neighbor existence checks

Current observations and environment feedback always override this skill.