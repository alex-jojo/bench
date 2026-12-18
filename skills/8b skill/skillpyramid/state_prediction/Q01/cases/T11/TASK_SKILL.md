# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K3's split-case rearrangement rule to predict the queue state after pressing K3 when green cards are split between halves.

## Possible Strategies
1. Confirm green card positions match the SPLIT case (one in first half, one in second half)
2. Execute K3's split-case rule: move rightmost green card to end of queue
3. Calculate new queue configuration based on the rearrangement

## Retrieved Lessons
- For K3's SPLIT case: move rightmost green card to end (verified in rearrangement-rules-for-keys-k1-k2-k3)

## Execution Checklist
- Verify green cards are in split positions (positions 3 and 5 in current queue)
- Identify rightmost green card (G56 at position 5)
- Remove G56 from position 5
- Insert G56 at end of queue (position 6)
- Confirm new queue order: [R3, B10, G18, R17, B46, G56]

## Cautions
- Assumes consistent application of K3's split-case rule
- Requires accurate identification of split positions
- No other actions should be taken during this press