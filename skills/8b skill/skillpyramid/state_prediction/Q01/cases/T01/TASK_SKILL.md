# Predict K3 Rearrangement for BOTH_RIGHT Green Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with Green inspection color and BOTH_RIGHT position case by applying standardized rearrangement rules.

## Possible Strategies
1. Confirm inspection color (G) and position case (BOTH_RIGHT)
2. Locate both Green cards in positions 4-6
3. Apply K3's BOTH_RIGHT rule: swap the two Green cards
4. Compute new queue configuration

## Retrieved Lessons
- **rearrangement-rules-for-keys-k1-k2-k3**: K3's BOTH_RIGHT case requires swapping Green cards in positions 4-6. This follows patterns observed in trajectories where Green cards in right half trigger a swap.

## Execution Checklist
- Verify inspection color is G and position case is BOTH_RIGHT
- Confirm both Green cards are in positions 4-6 (original queue: G28 at 4, G26 at 5)
- Apply swap operation to Green cards (positions 4 and 5)
- Record new queue state: [B87, R27, B53, G26, G28, R85]

## Cautions
- Rule applies only to original queue state
- Position case definitions are critical for rule application
- Same action may have varying effects across different states

Current observations and environment feedback always override this skill.