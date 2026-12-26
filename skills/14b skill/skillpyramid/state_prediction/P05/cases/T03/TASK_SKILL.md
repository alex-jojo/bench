# Predict G3 Click Effect for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph (button I) with value 1 in instance P05, applying boundary-aware transition rules.

## Possible Strategies
Apply the confirmed rule for g3: when clicked with value 1, flip the clicked cell and its right neighbor (if in bounds). Use original board values for simultaneous updates.

## Retrieved Lessons
- **g2-self-toggle-and-g3-right-flip**: Confirmed that g3 cells flip themselves and right neighbor when value is 1.
- **state-prediction-p05-h11**: Corroborates g3's right-neighbor flip behavior when value is 1.
- **state-prediction-p05-h07**: Notes edge case where diagonally down-right flip might occur, but this is not applicable here due to boundary constraints.

## Execution Checklist
1. **Identify clicked cell**: Button I (row 3, column 3) with value 1.
2. **Apply g3 rule for value 1**: 
   - Flip the clicked cell (I) from 1 → 0.
   - Check for right neighbor (column 4): Out of bounds, no change.
3. **Preserve other cells**: All cells except I remain unchanged.
4. **Construct new board state**: 
   - Original: 001110111 (A-I)
   - Updated: 001110110 (I flipped from 1 to 0)

## Cautions
- Do not assume diagonal or other neighbor effects unless explicitly stated in rules.
- Boundary clipping must be applied strictly (no neighbor updates beyond grid edges).
- Always use original board values for simultaneous updates, even if intermediate steps suggest changes.

Current observations and environment feedback always override this skill.