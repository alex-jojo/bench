---
name: state-prediction-q12-h09
description: |
  Skill for Instance Q12 using shared card-position-rearrangement logic
---

# State Prediction for Instance Q12

## Purpose
Execute card position rearrangements for key presses (K1, K2, K3) by delegating to the shared card-position-rearrangement logic, with observed rule exceptions for unhandled branches.

## When to Use
When processing key presses (K1, K2, K3) for Instance Q12, specifically for the tested branches (K2-BOTH_RIGHT, K3-SPLIT, K1-SPLIT) where explicit rules are defined.

## Inputs / Expected Context
- Current queue of six distinct cards
- Pressed key (K1, K2, K3) with its assigned inspection color (K1: B, K2: G, K3: R)
- Observed rule exceptions for unhandled branches (K1-BOTH_LEFT, K3-BOTH_LEFT)

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid branch | provides: card position rearrangement]

## Verification
- Confirm key press matches inspection color (K1-B, K2-G, K3-R)
- Validate branch type (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches card positions
- For tested branches, ensure observed rule patterns are applied via card-position-rearrangement
- For unobserved branches, verify fallback to card-position-rearrangement logic

## Constraints / Guardrails
- Only applies to Instance Q12 with the specific observed rule exceptions
- Does not handle unobserved branches (K1-BOTH_LEFT, K3-BOTH_LEFT) with explicit rules
- Requires exact two cards of the inspected color in the queue
- Depends on card-position-rearrangement for general branch handling

## Output
A new queue state with cards rearranged according to:
- Observed rules for tested branches (K2-BOTH_RIGHT, K3-SPLIT, K1-SPLIT)
- Default rearrangement logic for unobserved branches
