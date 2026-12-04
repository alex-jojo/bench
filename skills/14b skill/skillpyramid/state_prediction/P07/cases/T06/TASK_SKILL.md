# Predict Board State for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell (F) with glyph g2 when its value is 1, using glyph-specific rules and the original board state.

## Possible Strategies
1. Verify the clicked cell's value (1) and glyph (g2).
2. Apply the glyph-specific rule for g2: when value is 1, toggle only the clicked cell.
3. Use the original board state for simultaneous updates, ensuring no neighbor changes.

## Retrieved Lessons
- **cell-self-toggle**: Toggle the clicked cell's value (0↔1) without affecting neighbors.
- **state-prediction-p07-h16**: For g2, if the clicked cell is 1, toggle only the clicked cell (no neighbor effects).

## Execution Checklist
1. **Confirm the clicked cell**: Button F (position 6 in state_order "ABCDEFGHI") with value 1.
2. **Apply glyph rule for g2**: 
   - Since the clicked cell is 1, toggle only F (no neighbor changes).
   - Use the original board state "010111111" for updates.
3. **Calculate new state**:
   - Original: 0 1 0 1 1 1 1 1 1 (A-I)
   - After toggling F (position 6): 0 1 0 1 1 0 1 1 1

## Cautions
- Do not assume neighbor effects for g2 when value is 1 (rules confirm no changes).
- Ensure all updates are applied simultaneously using the original board state.
- Transition rules for other glyphs (g1, g3) are not relevant here.

Current observations and environment feedback always override this skill.