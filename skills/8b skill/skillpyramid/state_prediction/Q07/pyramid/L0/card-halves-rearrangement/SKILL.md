---
name: card-halves-rearrangement
description: |
  A reusable operation for moving cards between left and right halves of the queue based on their initial positions, used by K1, K2, and K3 in split cases.
---

# Card Halves Rearrangement

## Purpose
Move cards between the left (positions 1–3) and right (positions 4–6) halves of the queue based on their initial positions, as required by split cases for keys K1, K2, and K3.

## When to Use
- When a key (K1, K2, or K3) is pressed and the associated color's cards are split (one in each half).
- When the queue needs to transition between halves for specific card movement patterns.

## Inputs / Expected Context
- The current queue state with six distinct cards.
- The color associated with the pressed key (K1: Blue, K2: Red, K3: Green).
- The split case (one card in left half, one in right half).

## Workflow
1. Identify the two cards of the target color.
2. Determine which card is in the left half (positions 1–3) and which is in the right half (positions 4–6).
3. Move the right half card to the left half (position 3) and the left half card to the right half (position 4), preserving their order relative to the split.
4. If the right half card is already in position 3, move it to the left half (position 2).
5. If the left half card is already in position 4, move it to the right half (position 5).

## Verification
- Confirm the moved cards occupy positions 3 and 4 (or 2 and 5) in the new queue.
- Ensure the original card positions are adjusted accordingly (e.g., shifting other cards to maintain six-card order).

## Constraints / Guardrails
- Only applicable to split cases (one card in each half).
- Does not handle both-left, both-right, or unobserved cases.
- Assumes the same movement logic for all keys, with specific rules for K1, K2, and K3 defined in higher-level skills.

## Output
- A new queue state with the target color's cards swapped between halves, following the split-case movement pattern.

[reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping]
