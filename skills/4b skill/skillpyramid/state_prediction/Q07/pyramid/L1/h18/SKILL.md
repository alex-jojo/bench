---
name: state-prediction-q07-h18
description: |
  Delegates key press rearrangement rules to a shared skill for K1, K2, and K3 based on card positions.
---

# State Prediction Q07 H18

## Purpose
Delegates key press rearrangement rules to a shared skill for K1, K2, and K3 based on card positions.

## When to Use
- When analyzing key press effects on card queues.
- When determining rearrangement patterns for K1 (B), K2 (R), and K3 (G).

## Inputs / Expected Context
- The current queue of six cards.
- The key's color (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
[reuse skill: key-press-rearrangement | when: key pressed | provides: rearrange other color cards]

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
