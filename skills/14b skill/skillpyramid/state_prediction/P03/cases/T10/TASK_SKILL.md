# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (button I, glyph g1) with a known pre-click value (1) in a 3x3 grid.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and pre-click value (1).
2. Apply the transition rule for g1 when clicked on 1: flip the clicked cell and its right/down neighbors (if within bounds).
3. Update the board state using original values, clipping at boundaries.

## Retrieved Lessons
- **state-prediction-p03-h04**: Confirms g1 on 1 flips the clicked cell, right, and below neighbors (clipping at boundaries).
- **state-prediction-p03-h09**: Observes g1 on 1 flips the clicked cell and its right neighbor.
- **state-prediction-p03-h15**: Confirms g1 on 1 flips the clicked cell and its down/right neighbors.

## Execution Checklist
1. **Verify the clicked cell's position**: Button I is at row 3, column 3 (bottom-right corner).
2. **Check glyph and value**: Glyph is g1, pre-click value is 1.
3. **Apply transition rule**:
   - Flip the clicked cell (I) from 1 → 0.
   - Check for right (column 4, out of bounds) and down (row 4, out of bounds) neighbors. Both are clipped.
4. **Update board state**:
   - Original board: `000011111` (A=0, B=0, C=0, D=0, E=1, F=1, G=1, H=1, I=1).
   - After click: Only I changes from 1 → 0.
   - New board: `000011110`.

## Cautions
- **Boundary clipping**: Neighbors outside the grid (e.g., right of column 3 or below row 3) are ignored.
- **Rule consistency**: Some skills suggest g1 on 1 affects only right/down neighbors, while others imply only right. This skill assumes the most comprehensive rule (right/down) with boundary checks.
- **Unresolved cases**: No evidence of neighbor effects for g1 on 1 in some trajectories, but the most consistent rule applies here.

Current observations and environment feedback always override this skill.