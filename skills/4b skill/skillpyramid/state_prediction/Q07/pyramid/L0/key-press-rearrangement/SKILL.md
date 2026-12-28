---
name: key-press-rearrangement
description: |
  Rearranges the two cards of the other color based on the key's color position (BOTH_LEFT, BOTH_RIGHT, SPLIT).
---

# Key Press Rearrangement

## Purpose
Rearranges the two cards of the other color based on the key's color position (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## When to Use
- When a key (K1, K2, or K3) is pressed.
- When the key's color cards are in positions that require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key's color (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key-press | provides: rearrangement]
4. Swap the two cards of the other color based on the determined position relationship:
   - **BOTH_LEFT**: Swap the other color's cards to the right half.
   - **BOTH_RIGHT**: Swap the other color's cards to the left half.
   - **SPLIT**: Swap the other color's cards to adjacent positions in the right half.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
