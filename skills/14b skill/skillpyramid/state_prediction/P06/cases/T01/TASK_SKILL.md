# Predict Board State After Clicking g2 on Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a cell with glyph g2 on instance P06, applying transition rules for g2 when the clicked cell is 0.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and its original value (0).
2. Apply the rule for glyph g2 when clicked on 0: flip the clicked cell and its up neighbor (if in bounds).
3. Use the original board state to compute simultaneous updates.
4. Clip changes at board boundaries (e.g., no up neighbor for row 1).

## Retrieved Lessons
- **state-prediction-p06-h03**: For g2, if the clicked cell is 0, flip the clicked cell and its up neighbor. If the up neighbor does not exist (e.g., row 1), only the clicked cell is flipped.
- **state-prediction-p06-h10**: For g2, when clicked on 0, flip the cell itself. When clicked on 1, flip the cell, up, and left neighbors (if in bounds).
- **state-prediction-p06-h04**: For g2 on 0, flip self, left, and up neighbors (if in bounds). However, this conflicts with other rules and is not used here due to prioritization of h03 and h10.

## Execution Checklist
1. **Identify the clicked cell**: Button C (row 1, column 3), glyph g2, original value 0.
2. **Check glyph-specific rules for g2 on 0**: Flip the clicked cell (C) and its up neighbor (if exists).
3. **Apply boundary clipping**:
   - Up neighbor of C (row 1, column 3) is out of bounds (no row 0).
   - Only flip the clicked cell (C) itself.
4. **Compute new board state**:
   - Original board: `000011011` → [A=0, B=0, C=0, D=0, E=1, F=1, G=0, H=1, I=1].
   - Flip C (index 2) from 0 → 1.
   - Final board: `001011011`.

## Cautions
- **Rule conflicts**: Different retrieved skills provide conflicting rules for g2 on 0 (e.g., flipping self and up vs. self and left). This skill prioritizes rules from state-prediction-p06-h03 and h10.
- **Boundary handling**: Ensure no out-of-bounds neighbors are flipped (e.g., no up neighbor for row 1).
- **Simultaneous updates**: All changes are computed based on the original board state before the click.

Current observations and environment feedback always override this skill.