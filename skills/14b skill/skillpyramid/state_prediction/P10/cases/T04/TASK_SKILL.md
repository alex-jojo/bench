# Predict Board State After Clicking g2 (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules using the original board state.

## Possible Strategies
1. Identify the clicked cell (E) and its value (1).
2. Apply the g2 transition rule for value 1: toggle self and right neighbor.
3. Use the original board state for simultaneous updates.
4. Clip changes at board boundaries.

## Retrieved Lessons
- **toggle-cell-value**: Base operation for flipping cell values (0 ↔ 1).
- **state-prediction-p10-h14**: Confirmed that clicking g2 (value 1) toggles self and right neighbor.
- **state-prediction-p10-h16**: Emphasized simultaneous updates using the original board state.

## Execution Checklist
1. **Verify clicked cell value**: Confirm the clicked cell (E) has value 1.
2. **Apply g2 transition rule for value 1**:
   - Toggle E (from 1 → 0).
   - Toggle F (right neighbor of E) from 0 → 1.
3. **Clip at board boundaries**: F is column 3 (in bounds), so toggle is applied.
4. **Generate new board state**:
   - Original board: 000110110 (A=0, B=0, C=0, D=1, E=1, F=0, G=1, H=1, I=0).
   - After click: E=0, F=1. All other cells remain unchanged.

## Cautions
- Only the clicked cell (E) and its right neighbor (F) are modified.
- Changes are applied simultaneously using the original board state.
- No chained clicks or additional operations are triggered.
- Boundary clipping ensures no out-of-bounds toggles (e.g., no cell to the right of I).

Current observations and environment feedback always override this skill.