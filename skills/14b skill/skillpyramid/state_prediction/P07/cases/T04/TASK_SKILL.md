# Predict Board State for Instance P07 (g2 Click)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 in instance P07, following the specific transition rules for g2 when clicked on value 1

## Possible Strategies
Apply the glyph-specific transition rules for g2: flip the clicked cell (1→0) and flip the right neighbor if it was 1, using the original board state values

## Retrieved Lessons
- "state-prediction-p07-h08" provides the rule: when g2 is clicked on 1, flip self and right neighbor if it was 1
- "self-toggle" confirms that clicking toggles the cell value
- "state-prediction-p07-h17" validates that neighbor updates depend on original values

## Execution Checklist
1. Confirm clicked cell is H (row 3, column 2) with glyph g2
2. Verify pre-click value is 1 (from board "000100111")
3. Flip clicked cell H from 1 → 0
4. Check right neighbor I (original value 1) and flip it to 0
5. Leave all other cells unchanged
6. Combine results into new board state string

## Cautions
- Only apply to instance P07
- Do not trigger chained clicks
- Boundary clipping: no out-of-bounds neighbors
- Use original board values for all calculations

Current observations and environment feedback always override this skill.