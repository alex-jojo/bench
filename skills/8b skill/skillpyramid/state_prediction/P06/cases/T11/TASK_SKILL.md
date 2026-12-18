# Predict Board State After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g1 and value 1 in the P06 instance using value-dependent neighbor interaction rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (1)
2. Apply g1 transition rules: flip cell, right, and down neighbors
3. Handle boundary conditions by ignoring out-of-bounds neighbors
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- For g1 cells with value 1: flip cell, right, and down neighbors
- Use original board state for simultaneous updates
- Ignore out-of-bounds neighbors (e.g., no down neighbor for bottom row cells)

## Execution Checklist
- Confirm clicked cell is G (row 3, column 1) with value 1
- Identify right neighbor H (row 3, column 2) and down neighbor (non-existent)
- Flip cell G (1→0) and right neighbor H (1→0)
- Keep all other cells unchanged
- Verify final board state: 011011000

## Cautions
- Ensure simultaneous updates using original state
- Clip boundary neighbors (no down neighbor for G)
- Verify g1's specific flip behavior for value 1

Current observations and environment feedback always override this skill.