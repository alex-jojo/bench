---
name: state-prediction-q12-h08
description: |
  Skill for Instance Q12 with card-position-rearrangement reuse
---

# Skill for Instance Q12

## Purpose
Execute key-press actions for instance Q12 using card-position-rearrangement for color-based queue modifications.

## When to Use
When executing key presses (K1, K2, K3) in instance Q12, specifically for scenarios involving green (K2) and red (K3) card rearrangements.

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, or K3)
- Inspection color mapping: K1: B, K2: G, K3: R

## Workflow
1. For K2 (G): 
   [reuse skill: card-position-rearrangement | when: green cards in SPLIT positions | provides: move left green card to front]
2. For K3 (R): 
   [reuse skill: card-position-rearrangement | when: red cards in SPLIT positions | provides: swap positions 4 and 6]
3. For K1 (B): No reliable rule observed for SPLIT cases (positions 3 and 4 in step 4). Action results remain unconfirmed.

## Verification
- Confirm K2 and K3 actions match the card-position-rearrangement rules for SPLIT scenarios.
- Verify K1 actions are avoided due to unresolved behavior.

## Constraints / Guardrails
- K1 (B) behavior remains unconfirmed for SPLIT cases.
- Only applies to instance Q12 with the specific key-color mappings.
- Does not handle cases outside the observed SPLIT scenarios for K2 and K3.

## Output
Queue state modified according to K2/K3 rules for SPLIT scenarios or unchanged for unresolved K1 cases.
