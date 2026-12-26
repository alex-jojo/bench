# Glyph Transition Prediction for g2 Click (P04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 using state-dependent neighbor toggling rules and boundary clipping.

## Possible Strategies
1. Verify the clicked cell's glyph (g2) and value (1) from the observation
2. Apply g2's transition rule: toggle the cell and the cell to the right (if within bounds)
3. Use the original board state for simultaneous updates
4. Clip changes at boundaries when necessary

## Retrieved Lessons
- state-prediction-p04-glyph-transition: Uses state-dependent neighbor toggling and boundary clipping for glyph transitions. Specifically, g2 with value 1 toggles the cell and the cell to the right.

## Execution Checklist
- Confirm clicked cell is B (row 1, column 2) with glyph g2 and value 1
- Check original board state: 0 1 1 1 0 1 1 1 1 (A-I)
- Apply g2 rule for value 1: toggle cell B and cell C
- Calculate new values: B=0 (from 1), C=0 (from 1)
- Clip at boundaries: No out-of-bounds neighbors for cell C
- Final board state: 0 0 0 1 0 1 1 1 1

## Cautions
- Ensure all changes use the original board state for simultaneous updates
- Verify boundary conditions for cells at edges (e.g., cell C is within bounds)
- No chained clicks - only the clicked cell's rule is applied
- State dependency: Rules strictly based on value before clicking

Current observations and environment feedback always override this skill.