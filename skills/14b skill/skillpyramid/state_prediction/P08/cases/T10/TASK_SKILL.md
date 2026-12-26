# Predict Board State for Instance P08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Instance P08 based on glyph-specific transition rules

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on pre-click values, using simultaneous updates across the board

## Retrieved Lessons
- **state-prediction-p08-h12**: Confirmed that g1 cells with value 1 flip self and down-left neighbor (row+1, column-1)
- **state-prediction-p08-h01**: Confirmed that g1 cells with value 1 flip self and down-left neighbor (row+1, column-1)

## Execution Checklist
1. Identify clicked cell (E) and its glyph (g1)
2. Check pre-click value (1) from board state "000010100"
3. Apply g1 rule for value 1:
   - Flip self (E) from 1 → 0
   - Flip down-left neighbor (G) from 1 → 0
4. Leave all other cells unchanged
5. Construct new board state with simultaneous updates

## Cautions
- Only apply rules to original board state before click
- Clip at board boundaries (ignore out-of-bounds neighbors)
- Do not trigger chained clicks or additional transitions

Current observations and environment feedback always override this skill.