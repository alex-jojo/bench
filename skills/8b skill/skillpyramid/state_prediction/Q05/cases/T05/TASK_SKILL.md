# Predict K3 Rearrangement (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) with both Green cards in the left half (positions 1-3) using established rearrangement rules.

## Possible Strategies
1. Confirm Green card positions (G17, G2) are in left half (positions 1-3)
2. Apply K3's BOTH_LEFT rule: move right G to position 6
3. Generate next_state by reordering queue according to rule

## Retrieved Lessons
- For K3 (Green) in BOTH_LEFT case: move right G to position 6 (H01, H05, H11)
- Actions cost one press regardless of queue change
- Rules apply only to the inspected color (G for K3)

## Execution Checklist
- Verify Green cards are in positions 1-3: G17 (pos1), G2 (pos3)
- Apply rule: move right G (G2 at pos3) to position 6
- New queue: [G17, R84, B60, B35, R34, G2]

## Cautions
- Assumes rule consistency; actual behavior may vary
- No other card movements are required for this case
- Reward will be 1 if target reached, 0 otherwise

Current observations and environment feedback always override this skill.