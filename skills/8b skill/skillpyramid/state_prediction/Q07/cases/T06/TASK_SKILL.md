# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both Red (R) cards are in the left half (positions 1–3).

## Possible Strategies
1. Confirm K2's target color (Red, R).
2. Verify the current queue has both R cards in the left half.
3. Apply the specific rule for K2's BOTH_LEFT case: move the right R card to the right half (position 4), shifting other cards accordingly.

## Retrieved Lessons
- **card-halves-rearrangement**: Used for split cases, but not directly applicable here.
- **state-prediction-q07-h10**: For K2's BOTH_RIGHT case, move both R cards to the left half. By contrast, for BOTH_LEFT, move the right R card to the right half.
- **state-prediction-q07-h07**: Explicitly states that for K2's BOTH_LEFT case, the right R card is moved to the right half.

## Execution Checklist
1. **Verify Target Color**: Confirm K2 corresponds to Red (R).
2. **Check Position Case**: Ensure both R cards are in positions 1–3 (BOTH_LEFT).
3. **Identify Cards**: Locate the two R cards in the current queue.
4. **Move Right R Card**: Transfer the right R card (position 2) to the right half (position 4), shifting cards 3–6 left by one.
5. **Form New Queue**: Construct the new queue with updated positions.

## Cautions
- Assumes the rule for K2's BOTH_LEFT case applies directly.
- Ensure no other rules (e.g., for K1 or K3) interfere with the movement.
- Verify the movement logic matches the observed pattern in state-prediction-q07-h07.

Current observations and environment feedback always override this skill.