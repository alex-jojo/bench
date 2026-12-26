# Predict Next Board State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state-transition-prediction for instance P05 when clicking a cell with known glyph and value

## Possible Strategies
1. Identify the glyph of the clicked cell (F is g1)
2. Determine the clicked cell's original value (1)
3. Apply the g1 transition rule for value 1: flip the clicked cell and its down neighbor
4. Use original board values for simultaneous updates
5. Clip at board boundaries (no effect for edge cells)

## Retrieved Lessons
- From state-prediction-p05-h11: When g1 is clicked on 1, the clicked cell and its down neighbor are flipped
- From state-prediction-p05-h13: Confirmed that g1's 1-click rule affects down neighbor (I)
- From state-prediction-p05-h07: Trajectory H07 shows g1's 1-click affects only self and down neighbor

## Execution Checklist
1. Confirm clicked cell is F (row 2, column 3) with value 1
2. Flip clicked cell F (1 → 0)
3. Flip down neighbor I (row 3, column 3) from 0 → 1
4. Leave all other cells unchanged
5. Combine results into new board state

## Cautions
- Must apply changes simultaneously using original values
- Must not trigger chained clicks
- Must clip at board boundaries (no effect for I's down neighbor as it's on the bottom row)
- Must use exact neighbor relationships from retrieved rules

Current observations and environment feedback always override this skill.