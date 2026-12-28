---
name: state-prediction-q07-h08
description: |
  Applies key press rearrangement rules for K1 (B), K2 (R), and K3 (G) based on card positions.
---

# State Prediction Q07 H08

## Purpose
Applies key press rearrangement rules for K1 (B), K2 (R), and K3 (G) based on card positions.

## When to Use
- When a key (K1, K2, or K3) is pressed.
- When the key's color cards require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key's color (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
[reuse skill: key-press-rearrangement | when: key pressed | provides: rearrangement of other color's cards based on position]

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
