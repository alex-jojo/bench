---
name: state-prediction-q09-h04
description: |
  Provisional Skill for Instance Q09 with shared card-swapping operation
---

# Provisional Skill for Instance Q09

## Purpose
Apply inspection-specific card-repositioning rules for K2 (B) and K3 (G) while leveraging a reusable core mechanism for swapping cards across queue halves.

## When to Use
Triggered when pressing K2 (B) or K3 (G) with the inspection color's cards in configurations:
- BOTH_LEFT (both in positions 1–3)
- BOTH_RIGHT (both in positions 4–6)
- SPLIT (one in left half, one in right half)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (B/G) mapped to the pressed key
- Precise positions of the two cards matching the inspection color

## Workflow
1. [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection color's cards are in BOTH_LEFT/BOTH_RIGHT/SPLIT configuration | provides: card repositioning across queue halves]
2. For K2 (B), apply rules:
   - BOTH_LEFT: Move second blue card to position 6
   - SPLIT: Move left blue card to right half
   - BOTH_RIGHT: [Unobserved; effect unknown]
3. For K3 (G), apply rules:
   - SPLIT: Move both green cards to right half
   - BOTH_RIGHT: Split green cards across halves
   - BOTH_LEFT: Split green cards across halves

## Verification
Confirm queue state modifications align with:
- K2's observed rules for BOTH_LEFT/SPLIT
- K3's observed rules for SPLIT/BOTH_RIGHT/BOTH_LEFT
- Reuse reference's execution of core swapping mechanism

## Constraints / Guardrails
- Only applicable when exactly two cards of inspection color exist
- K2's BOTH_RIGHT case remains unobserved
- No evidence supports always/never conditions for unobserved states

## Output
Modified queue state reflecting inspection key press effects, with card repositioning handled via shared operation for configuration detection and higher-level rules for execution
