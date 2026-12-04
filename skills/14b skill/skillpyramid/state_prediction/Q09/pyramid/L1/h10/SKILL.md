---
name: state-prediction-q09-h10
description: |
  Provisional Skill for Instance Q09 with atomic swap delegation
---

# Provisional Skill for Instance Q09

## Purpose
Predict card repositioning outcomes for K1/K2/K3 presses in H10 trajectory, delegating core swap logic to a reusable operation

## When to Use
Triggered during Q09 instance execution when inspecting card positions in H10 trajectory

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection key (K1/K2/K3) press event
- Precise positions of inspection color cards (R/B/G)

## Workflow
1. For K1 (Red Inspection):
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_LEFT | provides: Swap red cards and move green from right to left]
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: BOTH_RIGHT | provides: Swap red cards and move green from left to right]
   
2. For K2 (Blue Inspection):
   - [reuse skill: swap-cards-across-halves-based-on-color-position | when: SPLIT | provides: Swap blue and green cards across halves]
   
3. For K3 (Green Inspection):
   - No confirmed patterns in observed H10 trajectory (BOTH_RIGHT configuration untested)
   - Avoid assuming behavior without further testing

## Verification
Confirm queue state matches expected outcomes from H10 steps 1-4 using referenced atomic operations

## Constraints / Guardrails
- K3 behavior remains unverified in this trajectory
- Only applies to H10 execution path with observed steps 1-4
- Depends on correct implementation of atomic swap operation

## Output
Queue state modifications consistent with H10 trajectory observations
