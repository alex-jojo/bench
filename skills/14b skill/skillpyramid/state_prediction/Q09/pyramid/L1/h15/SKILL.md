---
name: state-prediction-q09-h15
description: |
  Provisional Skill for Instance Q09 using card-swapping operation
---

# Provisional Skill for Instance Q09

## Purpose
Apply color-specific card-repositioning rules using a shared operational pattern for K1/K2/K3 based on inspection color distribution across queue halves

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
3. [reuse skill: swap-cards-across-halves-based-on-color-position | when: detected configuration | provides: card repositioning based on color distribution]
4. Apply color-specific rules through the shared operation (see verification for details)

## Verification
Confirm that card positions have been modified according to:
- K1: Split → right red to position 1, left red to 3; Both left → second red to position 6
- K3: Split → left green to 6, right green to 3; Both right → first green to position 2
- K2: Both left → second blue to position 6 (partial evidence)

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- K2 behavior for SPLIT or BOTH_RIGHT configurations remains unverified
- Assumes queue maintains six distinct cards throughout the operation

## Output
Modified queue state with cards repositioned according to the inspection color's configuration and color-specific rules
