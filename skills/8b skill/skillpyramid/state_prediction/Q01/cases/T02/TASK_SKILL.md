# Predict K2 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with a split color case by applying standardized rearrangement rules for blue cards.

## Possible Strategies
1. Confirm inspection color (B) and position case (SPLIT) for K2
2. Locate both blue cards in the current queue
3. Apply K2's split case rule: swap the two blue cards
4. Calculate resulting queue configuration

## Retrieved Lessons
- For K2 (Blue) in SPLIT case: Swap the two blue cards regardless of their specific IDs or positions, as observed in multiple trajectories.

## Execution Checklist
- Verify inspection color is B and case is SPLIT
- Confirm blue cards are in positions 3 and 6 (first half and second half)
- Swap B48 (position 3) and B45 (position 6)
- Resulting queue: [G70, G27, B45, R23, R80, B48]

## Cautions
- Assumes rule consistency for K2 split cases
- Requires accurate initial position detection
- No other actions needed as the rule directly applies to the current state

Current observations and environment feedback always override this skill.