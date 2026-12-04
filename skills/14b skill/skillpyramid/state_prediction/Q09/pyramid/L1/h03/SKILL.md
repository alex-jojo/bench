---
name: state-prediction-q09-h03
description: |
  Skill for Instance Q09
---

# Skill for Instance Q09

## Purpose
Apply specific card-repositioning rules for K1 (R), K2 (B), and K3 (G) based on inspection color positions in the queue.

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
2. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection color matches key and cards in BOTH_LEFT/BOTH_RIGHT/SPLIT | provides: reposition cards according to the inspection key's defined pattern]

## Verification
Confirm that card positions have been modified according to the referenced skill's rules for the detected configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT) and the specific key's defined pattern.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Specific swap patterns are delegated to `swap-cards-across-halves-based-on-color-position`
- No evidence for K1/K2/K3 when the inspected color's cards are in untested configurations (e.g., SPLIT, opposite halves)

## Output
Modified queue state with cards repositioned according to the inspection color's configuration and the referenced skill's rules
