# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both green cards are in the left half (positions 1-3).

## Possible Strategies
1. Identify the positions of both green cards in the current queue
2. Apply K3's BOTH_LEFT rearrangement rule: move right green card to position 6
3. Compute the new queue state by shifting cards accordingly

## Retrieved Lessons
- For K3 in BOTH_LEFT case: move right green card to position 6 (H01, H05, H11)
- When both green cards are in left half, the right green card (higher position number) is moved to position 6
- The left green card remains in its original position while other cards shift left

## Execution Checklist
- Verify both green cards are in positions 1-3 (current queue: G63[1], G61[3])
- Identify right green card at position 3 (G61)
- Move G61 to position 6
- Shift cards from positions 4-6 left by one position
- Confirm new queue: [G63, B74, R61, B88, R68, G61]

## Cautions
- Assumes consistent application of K3's BOTH_LEFT rule
- Requires exact position mapping for card movement
- Actions cost one press regardless of queue change

Current observations and environment feedback always override this skill.