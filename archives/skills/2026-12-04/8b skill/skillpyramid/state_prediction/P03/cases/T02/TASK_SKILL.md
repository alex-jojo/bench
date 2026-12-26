# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a click operation on a specific cell, applying glyph-specific transition rules based on the cell's value (0/1) and glyph type (g1/g2/g3).

## Possible Strategies
1. **Identify the clicked cell's glyph and value** from the observation
2. **Apply glyph-specific transition rules** using the base toggle operation
3. **Calculate neighbor cell modifications** based on glyph rules and cell value
4. **Generate the new board state** by applying changes simultaneously using the original board

## Retrieved Lessons
- **toggle-cell-value**: Flips the clicked cell's value (0 ↔ 1) as the base operation
- **state-prediction-p03-h20**: For glyph g2, value 0 only toggles the cell itself; value 1 behavior is unresolved
- **state-prediction-p03-h14**: Glyph-specific neighbor toggles are applied when value is 1

## Execution Checklist
1. **Verify clicked cell details**:
   - Cell: F (row 2, column 3)
   - Glyph: g2
   - Value before click: 1
2. **Apply transition rules**:
   - Since the clicked cell has glyph g2 and value 1, apply the unresolved rule (no explicit neighbor toggles documented)
   - Use the base toggle operation to flip the cell's value
3. **Calculate new state**:
   - Original board: 001101110
   - Toggle cell F (position 5 in 0-indexed sequence) from 1 → 0
   - New board: 001100110

## Cautions
- Transition rules for g2 with value 1 are unresolved in the provided data
- Always use the original board state for simultaneous updates
- Edge cells may have different neighbor interaction rules
- The base toggle operation is used when glyph-specific rules are incomplete

Current observations and environment feedback always override this skill.