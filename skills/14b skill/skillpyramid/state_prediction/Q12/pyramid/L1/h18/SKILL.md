---
name: state-prediction-q12-h18
description: |
  Provisional Skill for Instance Q12 with atomic rearrangement delegation
---

# Provisional Skill for Instance Q12

## Purpose
Execute card position rearrangements for key presses (K1, K2, K3) by delegating to the atomic card-position-rearrangement skill, with explicit handling of observed and unresolved cases.

## When to Use
When executing key presses (K1, K2, K3) in the Q12 instance, specifically for the observed cases documented in the skill's trajectory evidence.

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, or K3)
- Inspection color mapped to the key (K1: B, K2: G, K3: R)

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with valid inspection color | provides: branch-type determination and card rearrangement]
2. Validate key-color mapping (K1-B, K2-G, K3-R) and ensure exactly two cards of the inspected color exist in the queue.
3. For unresolved cases (K3-SPLIT, K2-BOTH_LEFT, K1-BOTH_LEFT), explicitly exclude execution and treat as unresolved per original documentation.

## Verification
- Confirm key press matches inspection color mapping.
- Validate branch-type determination aligns with card positions via the reused skill.
- Ensure unresolved cases are explicitly excluded from execution.

## Constraints / Guardrails
- Only applies to the specific key-color pairs (K1-B, K2-G, K3-R).
- Only handles observed cases (K1-BOTH_RIGHT/SPLIT, K3-BOTH_LEFT, K2-BOTH_RIGHT).
- Explicitly avoids assumptions for unresolved cases.

## Output
A new queue state with cards rearranged according to the observed rules, or no change for unresolved cases.
