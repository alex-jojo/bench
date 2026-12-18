# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a split color positioning (one card in each half) by applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the positions of the two G cards in the current queue.
2. Confirm the split case (one card in left half, one in right half).
3. Apply K3's split case rearrangement rule using the card-halves-rearrangement operation.
4. Generate the predicted queue state.

## Retrieved Lessons
- **card-halves-rearrangement**: Move the right half card to position 3 and the left half card to position 4 for split cases.
- **state-prediction-q07-h10**: K3 split cases trigger the card-halves-rearrangement operation.
- **state-prediction-q07-h06**: K3 split cases involve swapping cards between halves, but this is consistent with the card-halves-rearrangement logic.

## Execution Checklist
- **Identify G Cards**: Locate both G cards in the current queue.
- **Confirm Split Case**: Ensure one G card is in positions 1–3 (left half) and the other in positions 4–6 (right half).
- **Apply Rearrangement**: Move the right half G card to position 3 and the left half G card to position 4.
- **Generate New Queue**: Construct the new queue state with updated positions.

## Cautions
- Assumes consistent application of the card-halves-rearrangement rule for K3 split cases.
- Requires accurate identification of card positions to avoid errors.
- Does not handle unobserved cases (e.g., both-left or both-right configurations for G).

Current observations and environment feedback always override this skill.