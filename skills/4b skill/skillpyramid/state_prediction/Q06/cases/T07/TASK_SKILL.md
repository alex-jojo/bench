# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G in BOTH_RIGHT position case, applying standardized rearrangement rules.

## Possible Strategies
1. Confirm key color (G) and position case (BOTH_RIGHT) from the input parameters.
2. Locate both G cards in the current queue.
3. Apply the rearrangement rule for BOTH_RIGHT case: if both G cards are in positions 4–6, leave them unchanged; if not, move the right-half G card to the end of the queue.
4. Generate next_state by copying the cards in the original order, applying the rearrangement rule.

## Retrieved Lessons
- **card-rearrangement-based-on-branch**: Position case logic (BOTH_RIGHT) requires moving right-half cards to the end if not already there.
- **state-prediction-q06-h12**: K1 (G) in BOTH_RIGHT case moves right-half G card to end; left-half G card remains unchanged.
- **state-prediction-q06-h10**: K1 (G) in BOTH_RIGHT case moves both G cards to end if they are in the second half.

## Execution Checklist
- Confirm key is K1, color is G, and position case is BOTH_RIGHT.
- Identify both G cards in the current queue: G61 (position 5) and G2 (position 6).
- Apply BOTH_RIGHT rule: both G cards are already in positions 4–6, so no changes occur.
- Generate next_state by copying the original queue order: [R66, B24, R59, B43, G61, G2].

## Cautions
- The queue may remain unchanged if the cards are already in the correct position.
- A press that leaves the queue unchanged still costs one action.
- Always verify that the generated queue maintains 6 distinct cards and adheres to the position case rules.