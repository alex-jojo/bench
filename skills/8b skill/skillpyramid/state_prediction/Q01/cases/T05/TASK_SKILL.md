# Predict K1 Split Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when the inspected color is Red (R) and the position case is SPLIT.

## Possible Strategies
1. Confirm the positions of both Red cards in the current queue
2. Apply the K1 split-case rule: move rightmost R card to front
3. Compute the resulting queue configuration

## Retrieved Lessons
- For K1 with SPLIT case: "Move the rightmost R card to the front" (from rearrangement-rules-for-keys-k1-k2-k3)

## Execution Checklist
- Verify R card positions: R87 (position 1), R33 (position 6) → SPLIT case
- Execute: Move R33 (rightmost R) to front position
- Resulting queue: [R33, R87, G59, B80, B85, G1]

## Cautions
- Assumes consistent rule application across trajectories
- Requires accurate initial position detection
- No other actions needed for this specific case

Current observations and environment feedback always override this skill.