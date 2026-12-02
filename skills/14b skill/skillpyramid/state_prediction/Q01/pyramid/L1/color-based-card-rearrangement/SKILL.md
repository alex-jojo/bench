---
name: color-based-card-rearrangement
description: |
  Abstract pattern for deterministic card rearrangement triggered by key presses based on color-specific spatial configurations.
---

# Color-Based Card Rearrangement Pattern

## Purpose
Define a generalized framework for card manipulation where key presses (K1, K2, K3) trigger deterministic rearrangements of cards based on the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the target color's cards.

## When to Use
When executing tasks that require rearranging cards by pressing keys (K1, K2, K3) and the outcome depends on the positions of the two cards of the inspected color.

## Inputs / Expected Context
- A queue of six distinct cards with each color (R, B, G) appearing exactly twice.
- Inspection map specifying which key inspects which color (e.g., K1 → R, K2 → B, K3 → G).
- Current positions of the two cards for the inspected color (BOTH_LEFT, SPLIT, or BOTH_RIGHT).

## Workflow
1. Identify the color inspected by the pressed key (e.g., K1 → R).
2. Determine the spatial configuration of the two cards of that color:
   - BOTH_LEFT: Both cards in positions 1–3.
   - SPLIT: One card in positions 1–3, one in 4–6.
   - BOTH_RIGHT: Both cards in positions 4–6.
3. Apply the deterministic rearrangement rule specific to the key and configuration:
   - For example, K1 might swap cards when SPLIT, move cards when BOTH_LEFT, or swap when BOTH_RIGHT, depending on the lower-level skill's implementation.
4. Execute the rearrangement and update the queue state accordingly.

## Verification
- Confirm that the lower-level skills (e.g., state-prediction-q01-hXX) implement specific rules for each key-color and configuration combination.
- Ensure that the same key and configuration always produce the same rearrangement (as observed in all source skills).

## Constraints / Guardrails
- The same key and configuration must always apply the same rule (e.g., K2 with SPLIT must always swap cards).
- Unobserved configurations (e.g., K1 with BOTH_RIGHT) require further testing and should not be assumed.
- The abstract pattern does not replace lower-level skills but provides a framework for their composition.

## Output
A deterministic card queue state resulting from the key press and the spatial configuration of the inspected color's cards.
