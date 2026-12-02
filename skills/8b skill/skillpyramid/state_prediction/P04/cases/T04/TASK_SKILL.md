# Glyph Transition Prediction for g3 Click (P04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell with value 0 in a 3x3 grid using state-dependent neighbor toggling rules.

## Possible Strategies
1. Verify clicked cell (C) is g3 glyph and value 0
2. Apply g3 transition rule for 0 value: toggle cell and right neighbor (if within bounds)
3. Clip at boundaries for out-of-range neighbors
4. Maintain unchanged cells outside interaction range

## Retrieved Lessons
- **state-prediction-p04-glyph-transition**: Use g3's state-dependent right/left toggle logic, with boundary clipping. For 0 value, toggle cell and right neighbor (column+1). If out-of-bounds, only toggle cell itself.

## Execution Checklist
- Confirm clicked cell C (row 1, column 3) has glyph g3 and value 0
- Identify right neighbor (column 4) which is out-of-bounds
- Toggle cell C (0 → 1) as right neighbor is invalid
- Leave all other cells unchanged
- Output new board state: 101101001

## Cautions
- State dependency: Rules apply to original board state before click
- Boundary clipping: Right neighbor of column 3 is ignored
- No chained clicks: Only cell C is modified
- Verify neighbor direction is strictly right for g3 0-value rule

Current observations and environment feedback always override this skill.