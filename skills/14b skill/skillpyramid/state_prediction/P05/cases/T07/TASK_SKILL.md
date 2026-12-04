# Predict Next State for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for Instance P05 when clicking a specific glyph-cell with known pre-click value

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors based on the cell's pre-click value, using original board state for simultaneous updates

## Retrieved Lessons
- **state-prediction-p05-h12**: Confirmed g1 rules for value=1 (toggle self and cell below)
- **state-prediction-p05-h09**: Confirmed g1 behavior for value=1 (no exceptions observed)
- **state-prediction-p05-h18**: Confirmed boundary handling for cell below (I is valid target for F's toggle)

## Execution Checklist
1. **Identify clicked cell**: F (row 2, column 3, glyph g1)
2. **Check pre-click value**: 1 (confirmed by task instruction)
3. **Apply g1 rule for value=1**: 
   - Toggle F (from 1→0)
   - Toggle cell directly below (I, row 3, column 3)
4. **Boundary check**: I is within bounds (valid cell)
5. **Simultaneous update**:
   - Original board: 101001101
   - F (index 5) changes from 1→0
   - I (index 8) changes from 1→0
6. **Final board**: 101000100

## Cautions
- Rules for g1 when value=0 are untested and should not be assumed
- No chained clicks or intermediate rewards are considered
- All changes must be applied simultaneously using original board state

Current observations and environment feedback always override this skill.