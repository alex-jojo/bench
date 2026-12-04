---
name: state-prediction-q09-h12
description: |
  Skill for Instance Q09 with reuse of card-swapping operation
---

# Skill for Instance Q09

## Purpose
Handle K3 (Green) behavior in the specific case where Green cards are in SPLIT configuration by delegating to a reusable card-swapping operation.

## When to Use
Triggered when:
- Inspection key K3 (Green) is pressed
- Green cards are in **SPLIT** configuration (one in positions 1–3, one in 4–6)

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color mapping: K3 → Green
- Green cards in SPLIT configuration (one in left half, one in right half)

## Workflow
1. [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT Green cards | provides: card repositioning across halves]
2. Verify that the queue state reflects the outcome of the shared operation for SPLIT configuration (Green cards swapped across the queue midpoint)

## Verification
Confirm the queue state matches the expected outcome from the shared operation's rules for SPLIT configuration: Green cards at positions 3 and 4 are swapped after K3 press

## Constraints / Guardrails
- Only applies to SPLIT Green card configurations
- Relies on the shared card-swapping operation's implementation for SPLIT logic
- Does not handle untested cases (BOTH_LEFT/BOTH_RIGHT for Green)

## Output
Queue state with Green cards repositioned according to the shared card-swapping operation's rules for SPLIT configuration
