# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when the inspected color (B) is in a BOTH_LEFT configuration.

## Possible Strategies
1. Confirm the inspected color (B) is in BOTH_LEFT configuration (positions 1-3)
2. Apply the specific rearrangement rule for K3 key presses in BOTH_LEFT cases
3. Swap the two B cards within the left half while preserving other card positions

## Retrieved Lessons
- For BOTH_LEFT configurations, pressing K3 swaps the two B cards within the left half (positions 1-3)
- The left card remains in its original position within the left half
- K3 (B) may have exceptions in SPLIT cases, but this scenario is BOTH_LEFT

## Execution Checklist
- Verify both B cards are in positions 1-3 (left half)
- Identify the two B cards in the queue
- Swap their positions within the left half
- Maintain other cards in their original positions
- Confirm the new queue configuration matches the expected rearrangement

## Cautions
- Assumes consistent behavior for K3 in BOTH_LEFT configurations
- Requires accurate position case verification
- Does not handle SPLIT or BOTH_RIGHT cases
- Unchanged queues (e.g., symmetric color positions) are explicitly allowed

Current observations and environment feedback always override this skill.