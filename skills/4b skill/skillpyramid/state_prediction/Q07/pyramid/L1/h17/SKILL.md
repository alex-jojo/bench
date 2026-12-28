---
name: state-prediction-q07-h17
description: |
  Identifies key press rules for K1 (B), K2 (R), and K3 (G) to rearrange other color cards based on key position.
---

# State Prediction Q07 H17

## Purpose
Determine key press rules for rearranging other color cards based on the key's color position.

## When to Use
- When a key (K1, K2, or K3) is pressed.
- When the key's color cards are in positions requiring rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- Current queue of six cards.
- Key's color (B, R, or G).
- Positions of the key's color cards in the queue.

## Workflow
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key pressed | provides: rearrange other color cards based on key's position]

## Verification
- Confirm the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- Key's color must have exactly two cards in the queue.
- Other color must have exactly two cards in the queue.
- Rearrangement must follow rules for the key's color position.

## Output
Queue with other color's cards rearranged based on the key's color position.
