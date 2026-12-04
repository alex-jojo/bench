# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (R inspection) when both R cards are in the right half (positions 4–6).

## Possible Strategies
Apply the K1-specific rearrangement rule for the BOTH_RIGHT case: move the first three cards to the end and shift the right half (positions 4–6) left by one position, with the original position 1 card moving to the end.

## Retrieved Lessons
- "swap-cards-across-halves-based-on-color-position" provides the core mechanism for card repositioning based on spatial configuration.
- "state-prediction-q09-h13" demonstrates that pressing K1 with both R cards in the right half triggers a specific repositioning pattern where the first three cards move to the end and the right half shifts left.
- "state-prediction-q09-h06" shows how color-specific rules are applied using a shared repositioning operation.

## Execution Checklist
1. Confirm the inspection color for K1 is R.
2. Identify the positions of both R cards in the current queue.
3. Verify both R cards are in positions 4–6 (BOTH_RIGHT case).
4. Apply the K1 rearrangement rule for BOTH_RIGHT:
   - Move the first three cards (positions 1–3) to the end (positions 4–6).
   - Shift the right half (positions 4–6) left by one position, with the original position 4 card moving to position 3, original position 5 to position 4, and original position 6 to position 5.
   - The original position 1 card moves to position 6.
5. Calculate the resulting queue state.

## Cautions
- This rule assumes consistent behavior for K1's BOTH_RIGHT case, as observed in trajectory H13.
- Untested scenarios (e.g., K1 with split or left-half R cards) should not be assumed.
- Ensure accurate identification of card positions before applying the rule.

Current observations and environment feedback always override this skill.