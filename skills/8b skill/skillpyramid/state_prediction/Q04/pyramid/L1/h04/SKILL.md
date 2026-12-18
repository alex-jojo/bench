---
name: state-prediction-q04-h04
description: |
  Skill that delegates split-case card movement to a shared operation for K1, K2, and K3
---

## Skill: Delegated Split-Case Card Movement

## Purpose
Apply split-case card relocation rules for K1, K2, and K3 by reusing a shared operation.

## When to Use
- When handling split cases (one card of the target color in each half) for K1, K2, or K3.

## Inputs / Expected Context
- The queue contains exactly two cards of the target color (R for K1, G for K2, B for K3).
- The cards are split between left (positions 1–3) and right (positions 4–6) halves.

## Workflow
1. **Identify Key and Color**: Determine the target color based on the key (K1=R, K2=G, K3=B).
2. **Trigger Shared Operation**:
   - [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for R | provides: move right card to position 4]
   - [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for G | provides: move right card to position 3]
   - [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for B | provides: move right card to position 4]

## Verification
- Confirm the moved card is in the left half and the queue state matches the expected transformation.

## Constraints / Guardrails
- Only applicable during split cases.
- Assumes valid split case parameters (one card in each half).
- Rules for both-left/both-right scenarios are untested and not implemented.

## Output
- The right card of the target color is relocated to a specific position in the left half, altering the queue state accordingly.
