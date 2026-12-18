# Predict K2 Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K2's rearrangement rule to a queue with both blue cards in the right half positions, producing the predicted queue state after the press.

## Possible Strategies
1. Identify the positions of both blue cards in the current queue
2. Confirm the position case is BOTH_RIGHT (both cards in positions 4-6)
3. Execute K2's BOTH_RIGHT rule: move the leftmost blue card to the front

## Retrieved Lessons
- For K2's BOTH_RIGHT case, the leftmost blue card (earlier in the right half) is moved to the front position. This pattern was consistently observed in training data.

## Execution Checklist
- Verify blue cards are in positions 4-6 (current queue: B93 at 5, B91 at 6)
- Confirm both cards are blue (inspection color B)
- Apply rule: move leftmost blue card (B93) from position 5 to front
- Resulting queue: [B93, R67, G63, G90, R46, B91]

## Cautions
- This rule applies only to BOTH_RIGHT cases with K2
- Assumes consistent behavior across all instances with this case
- No other actions should be taken during this press