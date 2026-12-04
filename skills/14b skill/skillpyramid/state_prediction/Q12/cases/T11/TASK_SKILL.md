# Color-Queue Rearrangement K2-G Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue state prediction with color-based key actions for K2 (G) in BOTH_RIGHT configuration

## Possible Strategies
Apply position-case-specific rearrangement rule for K2 when G cards are in positions 4-6, based on observed patterns from instance Q12

## Retrieved Lessons
- "color-configuration-based-queue-rearrangement-framework" provides high-level schema for color-specific queue manipulation
- "state-prediction-q12-h19" documents that K2 (G) in BOTH_RIGHT configuration moves the first element of the right half (position 4) to the front of the queue

## Execution Checklist
1. Identify G cards in current queue: G27 (position 4), G99 (position 6)
2. Confirm configuration: BOTH_RIGHT (both G cards in positions 4-6)
3. Apply K2 rule for BOTH_RIGHT: Move position 4 (G27) to front of queue
4. Compute new queue: [G27, R43, B66, R13, B3, G99]

## Cautions
- Rearrangement rules may vary between instances even with same key/position case
- No explicit rules provided for K2's effect on G cards in BOTH_RIGHT configuration in this specific instance
- Must account for identical card IDs remaining in queue after rearrangement

Current observations and environment feedback always override this skill.