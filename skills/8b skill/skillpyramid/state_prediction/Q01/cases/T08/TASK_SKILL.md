# Predict K2 Rearrangement (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K2's rearrangement rule to the queue when both blue cards are in the left half (positions 1-3), producing the new queue configuration after the action.

## Possible Strategies
1. Confirm inspection color B matches K2's assigned color
2. Verify both blue cards are in positions 1-3 (BOTH_LEFT case)
3. Execute the move operation for K2 in BOTH_LEFT case
4. Validate the new queue state

## Retrieved Lessons
- From rearrangement-rules-for-keys-k1-k2-k3: For K2 (Blue) in BOTH_LEFT case, move the rightmost B card to the end of the queue.

## Execution Checklist
- Confirm inspection color is B (matches K2)
- Verify blue cards are at positions 1 and 2 (BOTH_LEFT)
- Move the rightmost B card (B63) from position 2 to position 6
- Resulting queue: [B76, R16, R25, G36, G31, B63]

## Cautions
- Assumes the rule table defines moving the rightmost B to the end for K2 in BOTH_LEFT
- Requires verification of initial position case before execution
Current observations and environment feedback always override this skill.