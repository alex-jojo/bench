---
name: state-prediction-q09-h05
description: |
  Provisional Skill for Instance Q09 with shared card-swap operation
---

# Provisional Skill for Instance Q09

## Purpose
Apply inspection-specific card-repositioning rules using a shared mechanism for determining color distribution across queue halves

## When to Use
Triggered during Q09 instance execution when K1/K2/K3 are pressed and their inspection color's cards are in specific spatial configurations

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection key press (K1/K2/K3)
- Precise positions of the two cards matching the inspection color

## Workflow
1. [reuse skill: swap-cards-across-halves-based-on-color-position | when: inspection color detected | provides: card position configuration analysis]
2. For K2 (B) - SPLIT: When blue cards are split, the first card is swapped with the blue card in the left half
3. For K1 (R) - SPLIT: When red cards are split, the first card is swapped with a green card in the left half
4. For K3 (G) - BOTH_LEFT: When both green cards are in positions 1-3, the first card is replaced with the red card from position 5

## Verification
Confirm queue modifications match the specific rules for:
- K2 SPLIT (blue cards split)
- K1 SPLIT (red cards split)
- K3 BOTH_LEFT (green cards in left half)

## Constraints / Guardrails
- Only applies to confirmed rules (K2 SPLIT, K1 SPLIT, K3 BOTH_LEFT)
- Excludes unconfirmed cases (K3 BOTH_LEFT ambiguity, K2 BOTH_RIGHT inconsistency)
- Requires exactly two cards of the inspection color in the queue

## Output
Modified queue state reflecting rule-specific card repositioning for confirmed cases
