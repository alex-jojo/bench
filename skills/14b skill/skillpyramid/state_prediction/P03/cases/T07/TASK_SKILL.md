# Predict Next Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for button click transitions in Instance P03, applying glyph-specific rules to compute the new board state.

## Possible Strategies
1. Identify the clicked button's glyph and its pre-click value (0 or 1)
2. Apply glyph-specific transition rules from retrieved skills
3. Update the board state using original values and simultaneous changes

## Retrieved Lessons
- **state-prediction-p03-h04**: Confirms g2 always flips only the clicked cell regardless of value (0 or 1)
- **state-prediction-p03-h15**: Confirms g2 flips only the clicked cell (no neighbor changes)
- **state-prediction-p03-h03**: Confirms g2 toggles only the clicked cell
- **state-prediction-p03-h08**: Notes g2 has no observed data but aligns with other skills' conclusions

## Execution Checklist
1. **Identify clicked cell**:
   - Button C (position 3 in state_order: A B C D E F G H I)
   - Glyph: g2 (from instance layout)
   - Pre-click value: 1 (from initial observation)

2. **Apply g2 transition rule**:
   - When g2 is clicked, **only the clicked cell flips** (0↔1)
   - No neighbor changes (confirmed across multiple retrieved skills)

3. **Update board state**:
   - Original board: `111001111` (positions 1-9)
   - Flip position 3 (C) from 1 → 0
   - All other cells remain unchanged

4. **Final board state**:
   - `110001111` (positions 1-9)

## Cautions
- Rules for g1 and g3 may have different neighbor effects, but g2 is consistently confirmed to affect only the clicked cell
- Always use original board values for simultaneous updates
- No chained clicks or intermediate rewards are considered

Current observations and environment feedback always override this skill.