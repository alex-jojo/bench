---
name: state-prediction-q12-h20
description: |
  Skill for Instance Q12 with position-rearrangement delegation
---

# State Prediction for Instance Q12

## Purpose
Predict card queue transformations based on key presses and confirmed rearrangement rules for specific key-branch combinations.

## When to Use
When processing key presses (K1, K2, K3) in Instance Q12, specifically for confirmed rules:
- K3 (R) with BOTH_RIGHT branch
- K2 (G) with SPLIT and BOTH_RIGHT branches

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1, K2, K3) and its associated inspection color (K1: B, K2: G, K3: R)
- Positions of the two cards of the inspected color

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with confirmed branch type | provides: card queue transformation]

## Verification
- Confirm branch type matches positions of inspected color cards.
- Validate that confirmed key-branch rules (K3-BOTH_RIGHT, K2-SPLIT, K2-BOTH_RIGHT) produce expected transformations.
- Note: K1 (B) cases remain unverified and require additional examples.

## Constraints / Guardrails
- Only applies to confirmed key-branch combinations (K3-BOTH_RIGHT, K2-SPLIT, K2-BOTH_RIGHT).
- K1 (B) cases are unresolved and should not be executed without further validation.
- Assumes consistent card positions across all steps for confirmed rules.

## Output
A transformed queue state based on the executed key-branch rule, or a note indicating unresolved cases for K1.
