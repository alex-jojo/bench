# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K3's rearrangement rule for the BOTH_RIGHT position case to transform the current queue.

## Possible Strategies
1. Identify the positions of the Red cards in the current queue.
2. Apply the BOTH_RIGHT rule for K3: move the right Red card to position 1.
3. Generate the new queue order based on the rule.

## Retrieved Lessons
- For K3 (Red) in BOTH_RIGHT case: move the right Red card to position 1. Example: R at positions 5 and 6 → move right R to position 1.

## Execution Checklist
- Confirm Red cards are in positions 4 and 6 (current queue: R12 at 4, R95 at 6).
- Move R95 (right Red) from position 6 to position 1.
- Maintain other cards in their original order relative to their positions.

## Cautions
- Ensure the rule applies only to the specified case (BOTH_RIGHT).
- Verify the same key/case pair uses the same rule across trajectories.
- Actions that leave the queue unchanged still cost one action.

Current observations and environment feedback always override this skill.