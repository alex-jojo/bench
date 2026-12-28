---
name: state-prediction-q07-h10
description: |
  Predicts key press rearrangement outcomes using a reusable atomic skill for color-based card swaps.
---

# State Prediction Q07 H10

## Purpose
Predicts the effects of key presses on card queues by delegating to a reusable atomic skill for color-based rearrangements.

## When to Use
- When analyzing key press outcomes for K1 (B), K2 (R), or K3 (G).
- When the queue contains exactly two cards of each color (R, B, G).

## Inputs / Expected Context
- The current queue of six cards.
- The key pressed (K1, K2, or K3).
- The positions of the key's color cards in the queue.

## Workflow
1. Identify the key's color (B for K1, R for K2, G for K3).
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key pressed | provides: color-based card swap]
   - For K1 (B): Call with color B and the determined position relationship.
   - For K2 (R): Call with color R and the determined position relationship.
   - For K3 (G): Call with color G and the determined position relationship.
4. Observe the resulting queue after the rearrangement.

## Verification
- Confirm that the key-press-rearrangement skill is invoked with the correct color and position relationship.
- Ensure the queue reflects the expected rearrangement of the other color's cards.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The position relationship must be one of BOTH_LEFT, BOTH_RIGHT, or SPLIT.

## Output
The queue after applying the key press rearrangement rules for the specified key and color.
