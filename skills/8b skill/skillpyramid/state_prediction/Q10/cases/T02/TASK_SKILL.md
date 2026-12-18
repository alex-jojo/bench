# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (R) when the color R cards are in a split position case.

## Possible Strategies
1. Identify the positions of both R cards in the current queue.
2. Confirm the split case (one R in first three positions, one in last three).
3. Apply K3's split-case rearrangement rule to generate the new queue order.

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: For K3 (R) in SPLIT case, move left R to position 2 and right R to position 5.
- **state-prediction-q10-h11**: Use shared position-case logic to detect and apply K3/R rules consistently.

## Execution Checklist
- **Identify R Positions**: Current queue is [B15, R82, B80, G85, R7, G27]. R cards are at positions 2 (R82) and 5 (R7).
- **Confirm Split Case**: R82 (position 2) is in the left half (1-3), R7 (position 5) is in the right half (4-6) → SPLIT case.
- **Apply K3 Split Rule**: Move left R (R82 at position 2) to position 2, right R (R7 at position 5) to position 5 → no change to queue.

## Cautions
- Assumes consistent rearrangement rules for K3's split case.
- Requires accurate initial position detection; if R positions differ, the rule may vary.
- A press that leaves the queue unchanged still costs one action but does not alter the state.

Current observations and environment feedback always override this skill.