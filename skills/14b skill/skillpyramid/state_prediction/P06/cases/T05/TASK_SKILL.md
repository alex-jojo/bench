# Predict Board State After Clicking g2 (Value 0) on Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 0 on instance P06, using observed transition rules.

## Possible Strategies
Apply the glyph-specific transition rule for g2 when the cell is 0: flip the clicked cell and its upper neighbor (if in bounds). Use the original board state to apply changes simultaneously.

## Retrieved Lessons
- **state-prediction-p06-h03**: Confirms that clicking a g2 cell with value 0 flips itself and the cell above (e.g., clicking H toggles H and E).
- **state-prediction-p06-h19**: Mentions flipping self, up, and left for g2=0, but this is inconsistent with h03's evidence.
- **state-prediction-p06-h18**: Describes g2 toggling self and left for value 1, but not for 0.

## Execution Checklist
1. **Identify the clicked cell**: Button H (row 3, column 2) with glyph g2 and value 0.
2. **Apply the g2=0 rule**: Flip the clicked cell (H) and its upper neighbor (E).
3. **Clip at boundaries**: Ensure no out-of-bounds modifications (e.g., no cell above row 1).
4. **Update the board**: Use the original board state (100000100) to apply changes simultaneously.

## Cautions
- Conflicting rules exist for g2=0 (some skills suggest flipping left neighbor, others only upper). Use h03's evidence as primary reference.
- Ensure all changes are applied based on the original board state, not intermediate updates.
- Boundary clipping is critical (e.g., no changes for out-of-bounds cells).

Current observations and environment feedback always override this skill.