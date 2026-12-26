---
name: state-prediction-q07-h08
description: |
  **Provisional Skill:**
---

When pressing a key, the two cards of its assigned color are rearranged based on position cases (BOTH_LEFT/BOTH_RIGHT/SPLIT) and color-specific rules. This skill delegates the core rearrangement logic to a shared atomic capability.

# Key-Press-Color-Position-Adjustment

## Purpose
Execute a key press to rearrange the two cards of the inspected color based on their initial positions and color-specific rules.

## When to Use
- When a key (K1, K2, K3) is pressed.
- When the two cards of the inspected color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The color assigned to the key (K1: B, K2: R, K3: G).
- The positions of the two cards of the inspected color.

## Workflow
1. Identify the two cards of the inspected color in the queue.
2. Determine their positions:
   - BOTH_LEFT: Both cards in positions 1–3.
   - BOTH_RIGHT: Both cards in positions 4–6.
   - SPLIT: One card in each half.
3. [reuse skill: key-press-color-position-adjustment | when: key pressed | provides: rearrange cards based on position and color rules]

## Verification
- Confirm the two cards of the inspected color are moved according to the position case and color-specific rules.
- Check that the queue state reflects the rearrangement.

## Constraints / Guardrails
- The key press must be for the correct color (K1: B, K2: R, K3: G).
- The position case (BOTH_LEFT/BOTH_RIGHT/SPLIT) must be determined accurately.
- The rearrangement rules must be applied consistently for each color.

## Output
The updated queue with the two cards of the inspected color rearranged based on the key press and position case.
