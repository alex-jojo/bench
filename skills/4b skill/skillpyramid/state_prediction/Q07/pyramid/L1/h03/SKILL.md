---
name: state-prediction-q07-h03
description: |
  Identifies key press rearrangement rules for K1 (B), K2 (R), and K3 (G) based on card positions. Delegates concrete card swaps to the key-press-rearrangement skill.
---

# State Prediction Q07 H03

## Purpose
Identifies key press rearrangement rules for K1, K2, and K3 based on card positions. Delegates concrete card swaps to the key-press-rearrangement skill.

## When to Use
- When analyzing key press effects on card positions.
- When determining rearrangement rules for K1 (B), K2 (R), or K3 (G).

## Inputs / Expected Context
- Current queue of six cards.
- Key pressed (K1, K2, or K3).
- Positions of the key's color cards in the queue.

## Workflow
1. Identify the key's color (B, R, or G) and its two cards in the queue.
2. Determine the position relationship (BOTH_LEFT, BOTH_RIGHT, or SPLIT) of the key's color cards.
3. [reuse skill: key-press-rearrangement | when: key color and card positions | provides: rearrangement of other color's cards]
4. Verify that the other color's cards are swapped according to the key's color position.

## Verification
- Confirm that the other color's cards are swapped according to the key's color position.
- Ensure the queue reflects the correct rearrangement after the swap.

## Constraints / Guardrails
- The key's color must have exactly two cards in the queue.
- The other color must have exactly two cards in the queue.
- The key-press-rearrangement skill must be called with valid parameters.

## Output
The queue with the other color's cards rearranged based on the key's color position.
