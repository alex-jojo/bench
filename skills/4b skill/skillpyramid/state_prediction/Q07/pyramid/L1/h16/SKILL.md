---
name: state-prediction-q07-h16
description: |
  Identifies rearrangement rules for K1 (B) and K2 (R) based on card positions and key presses.
---

# State Prediction Q07 H16

## Purpose
Identifies rearrangement rules for K1 (B) and K2 (R) based on card positions and key presses.

## When to Use
- When analyzing key press rules for K1 (B) and K2 (R).
- When evaluating trajectory data for position-dependent card swaps.

## Inputs / Expected Context
- Current queue of six cards.
- Key pressed (K1 or K2).
- Positions of the key's color cards in the queue.

## Workflow
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key pressed | provides: rearrange other color's cards based on position]

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
