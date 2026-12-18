# Predict Board State After G1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph button with value 1, applying transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the glyph of the clicked button (F) and confirm its value (1)
2. Apply g1's transition rules: flip the clicked cell and its down neighbor
3. Calculate the new board state using simultaneous updates from the original state

## Retrieved Lessons
- Use the glyph-specific rules from board-transition-rules-g1-g2-g3 for transition calculations
- Handle boundary conditions by ignoring out-of-bounds neighbors

## Execution Checklist
- Verify the clicked cell (F) has glyph g1 and value 1
- Identify the down neighbor (I) of the clicked cell
- Flip the clicked cell (F) and its down neighbor (I) using original values
- Maintain all other cells unchanged
- Confirm the new state follows simultaneous update rules

## Cautions
- Ensure neighbor interactions use original values, not updated ones
- Verify boundary conditions for edge cells
- No chained effects or intermediate rewards are considered

Current observations and environment feedback always override this skill.