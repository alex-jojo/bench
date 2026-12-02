# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the new queue state after pressing a key (K1, K2, K3) based on the color-specific spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards.

## Possible Strategies
1. Identify the color inspected by the pressed key (K3 → G).
2. Locate both cards of the inspected color in the current queue.
3. Determine their position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
4. Apply the known rearrangement rule for the key and position case.
5. Compute the new queue state based on the rule.

## Retrieved Lessons
- **color-based-card-rearrangement**: Key presses trigger deterministic rearrangements based on the spatial configuration of the inspected color's cards.
- **state-prediction-q01-h08**: When K3 is pressed and both green cards are in the right half (BOTH_RIGHT), they are swapped.
- **state-prediction-q01-h13**: K3's behavior for BOTH_LEFT involves moving the leftmost card to the front and the rightmost to the end.
- **state-prediction-q01-h17**: K3's SPLIT case involves swapping and repositioning cards within the right half.

## Execution Checklist
1. **Identify inspected color**: For K3, the inspected color is green (G).
2. **Locate green cards**: In the current queue `[B87, R27, B53, G28, G26, R85]`, green cards are at positions 4 (G28) and 5 (G26).
3. **Determine position case**: Both green cards are in positions 4–6 → **BOTH_RIGHT**.
4. **Apply rule for K3 + BOTH_RIGHT**: From **state-prediction-q01-h08**, pressing K3 swaps the two green cards when they are in the right half.
5. **Compute new queue**: Swap G28 (position 4) and G26 (position 5). Resulting queue: `[B87, R27, B53, G26, G28, R85]`.

## Cautions
- Rules are instance-specific and may not generalize across configurations.
- Position case must be strictly determined by card positions (1–3 = left, 4–6 = right).
- Always verify that the same key and position case combination applies the same rule within a single instance.

Current observations and environment feedback always override this skill.