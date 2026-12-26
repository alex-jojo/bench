# Predict Board State for Instance P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3x3 board state after clicking a specific cell (F, glyph g2) with value 1, applying glyph-specific toggle rules.

## Possible Strategies
Apply the glyph-specific toggle rule for g2 when value is 1: toggle the clicked cell and its right neighbor (if in bounds), using the original board state for simultaneous updates.

## Retrieved Lessons
- **toggle-cell-value**: Toggle operations are central to state transitions (e.g., flipping 1→0 or 0→1).
- **state-prediction-p10-h14**: For g2 cells with value 1, toggle self and right neighbor (if in bounds).
- **state-prediction-p10-h16**: Apply changes simultaneously using original board state, clip at boundaries.

## Execution Checklist
1. **Identify clicked cell**: F (row 2, column 3), glyph g2, value 1.
2. **Apply g2 rule for value 1**: 
   - Toggle F (column 3) from 1 → 0.
   - Check for right neighbor (column 4): out of bounds (max column 3), so no change.
3. **Preserve original board state**: All other cells remain unchanged.
4. **Construct new board state**:
   - Original: 1 0 1 0 1 1 0 0 1 (A-I)
   - New: 1 0 1 0 1 0 0 0 1

## Cautions
- Rules for g2 when value is 0 are untested.
- No neighbor effects beyond specified rules (e.g., no left or down neighbors toggled for g2).
- Always use original board state for simultaneous updates; do not chain clicks.

Current observations and environment feedback always override this skill.