# Predict K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply K1's SPLIT rearrangement rule to swap blue cards between halves of the queue.

## Possible Strategies
1. Identify blue card positions in the current queue
2. Execute K1's SPLIT case rule: move left blue card to position 2, right blue card to position 5
3. Generate new queue state based on rearrangement

## Retrieved Lessons
- For K1 (Blue) in SPLIT case: move left blue card to position 2, right blue card to position 5 (H01, H07, H14)
- Actions cost one press regardless of queue change

## Execution Checklist
- Confirm blue cards are in SPLIT case (one in 1-3, one in 4-6)
- Move left blue card (position 3) to position 2
- Move right blue card (position 4) to position 5
- Maintain other cards in original order

## Cautions
- Assumes fixed rule mapping for K1's SPLIT case
- Requires exact position tracking of blue cards
- Current observations and environment feedback always override this skill