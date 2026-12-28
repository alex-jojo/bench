# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and position case BOTH_RIGHT by applying standardized card rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm their positions fall within the RIGHT_HALF (positions 4-6).
3. Apply the rearrangement rule for BOTH_RIGHT case (swap the two G cards in the right half).

## Retrieved Lessons
- **card-rearrangement-based-on-branch**: Rearrangement logic based on key color and position cases.
- **state-prediction-q06-h12**: K1 (G) SPLIT case moves the right green card to the end.
- **state-prediction-q06-h10**: K1 (G) BOTH_RIGHT case moves the green cards to the end.

## Execution Checklist
1. **Locate G cards**: Check positions 4-6 for both G cards.
   - Current queue: [B44, R61, R88, G38, B82, G29].
   - G cards at positions 4 (G38) and 6 (G29).
2. **Verify case**: Both G cards are in positions 4-6 → BOTH_RIGHT.
3. **Apply rearrangement**:
   - Swap the two G cards in the right half (positions 4 and 6).
   - New positions: G29 (position 4), B82 (position 5), G38 (position 6).

## Cautions
- Ensure the case is correctly identified before applying the rule.
- Swapping must occur only between the two G cards in the right half.
- Maintain 6 distinct cards in the queue.
- Use exact position mapping for card swaps/moves.

Current observations and environment feedback always override this skill.