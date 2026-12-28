---
name: key-press-state-prediction
description: |
  Predicts key press outcomes by delegating to the key-press-rearrangement skill for color-based card swaps.
---

# Key Press State Prediction

## Purpose
Predict the outcome of key presses in card-based tasks by applying color-specific rearrangement rules through the key-press-rearrangement skill.

## When to Use
- When analyzing key press sequences in a state-prediction task.
- When the key's color cards require rearrangement (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Inputs / Expected Context
- The current queue of six cards.
- The key being pressed (K1, K2, or K3).
- The color associated with the key (B, R, or G).
- The positions of the key's color cards in the queue.

## Workflow
1. Identify the key's color and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key's color cards in positions requiring rearrangement | provides: rearranged queue]
4. Verify the queue reflects the correct rearrangement after the swap.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The rearrangement must follow the specified rules for the key's color position.

## Output
The queue with the other color's cards rearranged based on the key's color position.
