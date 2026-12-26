---
name: state-prediction-q09-h17
description: |
  Provisional Skill for Instance Q09 with shared card-swapping operation
---

# Provisional Skill for Instance Q09

## Purpose
Apply color-specific card repositioning rules for K1/K2/K3 based on inspection color distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT), delegating core swapping to a shared operation

## When to Use
Triggered when pressing K1/K2/K3 and the inspection color's cards are in:
- **K3 (G) - Split Case:** Both G cards are split across queue halves
- **K2 (B) - Split Case:** Both B cards are split across queue halves
- **K2 (B) - Both Left Case:** Both B cards are in positions 1–3

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color (R/B/G) mapped to the pressed key
- Precise positions of the two cards matching the inspection color

## Workflow
1. Identify the two cards of the inspection color in the queue
2. Determine their spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT)
3. [reuse skill: swap-cards-across-halves-based-on-color-position | when: color distribution matches rule | provides: card repositioning]

## Verification
Confirm card positions match the rule-specific outcomes documented in the Workflow section

## Constraints / Guardrails
- Only applies to supported cases (K3 split G, K2 split B, K2 both-left B)
- Avoid assuming behavior for untested cases (K2 both-right B, K1 any case)
- Requires exactly two cards of the inspection color in the queue

## Output
Modified queue state with cards repositioned according to the triggered rule
