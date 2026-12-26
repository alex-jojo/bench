# Predict Board State After Clicking g2 Cell C

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Board-state prediction for Instance P06 when clicking a g2 cell with initial value 0.

## Possible Strategies
Apply the glyph-specific transition rule for g2: toggle the clicked cell and its left neighbor (if in bounds), using the original board state and clipping at boundaries.

## Retrieved Lessons
- **state-prediction-p06-h03**: Confirmed that g2 cells with value 0 toggle themselves and their upper neighbor, but this rule may not apply to edge positions.
- **state-prediction-p06-h11**: Suggested that g2 cells with value 0 toggle themselves and two positions to the left, but this contradicts other observations.
- **state-prediction-p06-h18**: Most consistent rule: g2 cells toggle themselves and their immediate left neighbor regardless of their initial value.

## Execution Checklist
1. **Identify the clicked cell** (C, row 1, column 3) and its glyph (g2) and initial value (0).
2. **Apply the g2 transition rule**: Toggle the clicked cell (C) and its left neighbor (B) using the original board state.
3. **Clip changes at board boundaries**: No out-of-bounds modifications.
4. **Update the board state** with all changes applied simultaneously.

## Cautions
- Conflicting rules exist for g2 (toggle upper vs. left neighbor). Prioritize the most consistent rule from state-prediction-p06-h18.
- Ensure simultaneous updates using original values before the click.
- Boundary clipping: No effect for out-of-bounds cells (e.g., no cell above row 1).

Current observations and environment feedback always override this skill.