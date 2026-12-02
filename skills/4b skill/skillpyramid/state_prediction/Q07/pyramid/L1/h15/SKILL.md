---
name: state-prediction-q07-h15
description: |
  **Provisional Skill:** When pressing a key, identify the two cards of the inspected color and rearrange them based on position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) and color-specific rules.
---

# State-Prediction-Q07-H15

## Purpose
Execute a key press to rearrange the two cards of the inspected color based on their positions and color-specific rules.

## When to Use
- When a key (K1, K2, K3) is pressed.
- When the two cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The color assigned to the key (K1: B, K2: R, K3: G).
- The positions of the two cards of the inspected color.

## Workflow
[reuse skill: key-press-color-position-adjustment | when: key pressed and color assigned | provides: rearrangement of two cards based on position case and color rules]

## Verification
- Confirm the two cards of the inspected color are moved according to the position case and color-specific rules.
- Check that the queue state reflects the rearrangement.

## Constraints / Guardrails
- The key press must be for the correct color (K1: B, K2: R, K3: G).
- The position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) must be determined accurately.
- The rearrangement rules must be applied consistently for each color.

## Output
The updated queue with the two cards of the inspected color rearranged based on the key press and position case.
