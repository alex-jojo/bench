---
name: state-prediction-q09-h14
description: |
  Provisional Skill for Instance Q09 with shared repositioning logic
---

# Provisional Skill for Instance Q09

## Purpose
Apply color-specific card repositioning rules using a shared mechanism for detecting card configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT)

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
3. Execute the specific swap pattern defined by the higher-level rules:
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: configuration is BOTH_LEFT/BOTH_RIGHT/SPLIT | provides: trigger repositioning based on higher-level rules]

## Verification
Confirm that the shared skill 'swap-cards-across-halves-based-on-color-position' was triggered with the correct configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT) and executed the corresponding repositioning.

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspection color exist
- Specific swap patterns depend on higher-level rules defined in this skill
- Assumes queue maintains six distinct cards throughout the operation
- Unresolved cases require further testing (e.g., K2 with left B in position 3, K3 with Gs in non-middle-right positions)

## Output
Modified queue state with cards repositioned according to the inspection color's configuration and the referenced skill's rules
