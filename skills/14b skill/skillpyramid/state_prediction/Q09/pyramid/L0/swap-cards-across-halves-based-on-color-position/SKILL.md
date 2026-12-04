---
name: swap-cards-across-halves-based-on-color-position
description: |
  Reusable operation to reposition cards between queue halves based on inspection color's distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT)
---

# Swap Cards Across Halves Based on Inspection Color Position

## Purpose
Handle the core mechanism of repositioning cards between the left (positions 1–3) and right (positions 4–6) halves of the queue based on the spatial configuration of the inspection color's two cards.

## When to Use
Triggered when the inspection key (K1/K2/K3) is pressed and its assigned color's two cards are in:
- BOTH_LEFT (both in positions 1–3)
- BOTH_RIGHT (both in positions 4–6)
- SPLIT (one in left half, one in right half)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (R/B/G) mapped to the pressed key
- Precise positions of the two cards matching the inspection color

## Workflow
1. Identify the two cards of the inspection color in the queue
2. Determine their spatial configuration:
   - BOTH_LEFT if both in positions 1–3
   - BOTH_RIGHT if both in positions 4–6
   - SPLIT if one in left half and one in right half
3. [reuse skill: swap-cards-across-halves-based-on-color-position | when: detected configuration | provides: card repositioning execution]

## Verification
Confirm that card positions have been modified according to the higher-level skill's rules for the detected configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT)

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Does not define specific swap patterns - those are handled by higher-level skills
- Assumes queue maintains six distinct cards throughout the operation

## Output
Modified queue state with cards repositioned according to the inspection color's configuration and the referenced skill's rules
