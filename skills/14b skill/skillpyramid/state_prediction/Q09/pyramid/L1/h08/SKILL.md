---
name: state-prediction-q09-h08
description: |
  Provisional Skill for Instance Q09 with shared repositioning logic
---

# Provisional Skill for Instance Q09

## Purpose
Apply trajectory-specific card repositioning rules for observed cases in H08, delegating core position detection to a reusable operation.

## When to Use
Triggered when processing the observed rules from trajectory H08 for K1/K2/K3 presses, specifically for tested configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT).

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
3. [reuse skill: swap-cards-across-halves-based-on-color-position | when: configuration determined | provides: reposition cards based on configuration]

## Verification
Confirm that card positions have been modified according to the specific rules observed in H08 for the detected configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT)

## Constraints / Guardrails
- Only applicable for configurations tested in H08 (untested cases remain unresolved)
- Assumes queue maintains six distinct cards throughout the operation
- Specific swap patterns are defined by the original H08 trajectory rules

## Output
Modified queue state with cards repositioned according to the observed rules for trajectory H08
