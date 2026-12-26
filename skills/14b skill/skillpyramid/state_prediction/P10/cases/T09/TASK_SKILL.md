# Predict Board State for Instance P10

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell in a 3x3 grid puzzle with glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and original value
2. Apply the toggle operation to the clicked cell
3. Determine affected neighbors based on glyph rules
4. Update neighbor values using the neighbor table
5. Generate the new board state

## Retrieved Lessons
- **toggle-clicked-cell-value**: Provides the base toggle operation for any glyph (0 ↔ 1)
- **state-prediction-p10-h05**: Indicates that for glyph g2, clicking toggles the cell itself only (no neighbor effects)
- **state-prediction-p10-h12**: Suggests using glyph-specific transition rules with reused toggle operation

## Execution Checklist
1. **Identify clicked cell**: Button F (row 2, column 3) with glyph g2
2. **Check original value**: 1 (from board state 101011001)
3. **Apply toggle operation**: Flip clicked cell (1 → 0) using `toggle-clicked-cell-value` skill
4. **Check neighbor rules for g2**: No neighbor modifications required (per state-prediction-p10-h05)
5. **Clip at boundaries**: No out-of-bounds neighbors to modify
6. **Generate new board state**: Apply changes to original board state

## Cautions
- Must use original board values for neighbor calculations
- Boundary clipping must be enforced for out-of-range neighbors
- No chained clicks or intermediate rewards to consider

Current observations and environment feedback always override this skill.