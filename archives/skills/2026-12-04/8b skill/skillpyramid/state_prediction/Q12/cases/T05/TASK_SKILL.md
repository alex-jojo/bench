# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the card queue state after pressing K2 (Green) when both Green cards are in the left half (positions 1-3).

## Possible Strategies
1. Verify Green cards are in positions 1-3 (BOTH_LEFT)
2. Apply color-specific swapping rule for Green cards in BOTH_LEFT case
3. Predict queue state after K2 press using observed patterns

## Retrieved Lessons
- **K2 (Green) - BOTH_LEFT Rule**: Move both Green cards to the front (positions 1-2) as observed in state-prediction-q12-h03. This involves shifting cards in the left half to make space for the Green cards.
- **Consistent Rearrangement**: The same key-color pair uses the same rule for identical position cases (color-position-rearrangement-schema).
- **Action Cost**: Even if the queue remains unchanged, the action still consumes one budget unit.

## Execution Checklist
1. **Verify Position Case**: Confirm both Green cards are in positions 1-3 (current queue: G63 at 1, G37 at 3)
2. **Apply Rule**: Move both Green cards to positions 1-2
   - G63 remains at position 1
   - G37 moves to position 2
   - Shift cards in positions 2-3 right by one
3. **Predict New Queue**: [G63, G37, R15, B38, B64, R55]

## Cautions
- Assumes consistent rearrangement rules for Green in BOTH_LEFT case
- Requires verified position case before applying transformations
- No observed examples for K2 in BOTH_LEFT beyond this case

Current observations and environment feedback always override this skill.