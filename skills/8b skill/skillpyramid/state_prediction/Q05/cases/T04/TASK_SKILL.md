# Predict K3 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) with a SPLIT position case by applying predefined rearrangement rules.

## Possible Strategies
1. Confirm K3's target color is Green (G)
2. Verify current queue has one G in first three positions (positions 1-3) and one in last three positions (positions 4-6)
3. Apply Green card rearrangement rule for SPLIT case: move left G to position 2, right G to position 5

## Retrieved Lessons
- For K3 (Green) in SPLIT case: move left G to position 2, right G to position 5 (H01, H07, H14)
- Actions cost one press regardless of queue change

## Execution Checklist
- Confirm Green cards are in SPLIT positions (one in 1-3, one in 4-6)
- Apply rule: move left G to position 2, right G to position 5
- Verify new queue state reflects the rearrangement

## Cautions
- Assumes consistent rule application for same key/case pairs
- Requires accurate initial state observation
- Unobserved cases may behave differently

Current observations and environment feedback always override this skill.