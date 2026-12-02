# Glyph Transition Prediction for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with value 1 in a 3x3 grid using state-dependent neighbor toggling rules.

## Possible Strategies
1. Confirm the clicked cell's glyph (g3) and value (1) from the observation
2. Identify the cell's position (row 1, column 3) and determine valid neighbors
3. Apply g3's rule for value 1: toggle the cell and the cell to the left
4. Calculate new values using the original board state before any changes
5. Clip at boundaries (no action needed for column 3 as left neighbor exists)

## Retrieved Lessons
- Use the unified rules for g1/g2/g3 with value-dependent neighbor toggling
- Always calculate changes from the original board state
- Handle boundary conditions by ignoring out-of-bounds neighbors

## Execution Checklist
- Verify clicked cell is g3 with value 1 (confirmed: button C, before=101001101)
- Identify left neighbor (cell B, column 2)
- Toggle cell C (1→0) and cell B (0→1) using original values
- Maintain other cells unchanged (A=1, D=0, E=0, F=1, G=1, H=0, I=1)
- Confirm final state: 1 1 0 0 0 1 1 0 1 → "110001101"

## Cautions
- Ensure all calculations use the original board state (before=101001101)
- Boundary cells may have fewer neighbors but follow same rules
- No chained clicks - only the clicked cell's rule is applied
Current observations and environment feedback always override this skill.