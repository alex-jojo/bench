---
name: state-prediction-q12-h01
description: |
  Skill for Instance Q12 with position-rearrangement reuse
---

# State Prediction for Instance Q12

## Purpose
Predict card position transformations based on key presses and color inspection rules, delegating both branch type determination and rearrangement logic to a shared atomic operation.

## When to Use
When executing key presses (K1-K3) in Instance Q12, requiring card position adjustments based on inspected color distribution (BOTH_LEFT/BOTH_RIGHT/SPLIT).

## Inputs / Expected Context
- Current queue of six distinct cards
- Key press (K1-K3) with associated inspection color (B/G/R)

## Workflow
1. [reuse skill: card-position-rearrangement | when: key press with inspection color | provides: card position transformation]

## Verification
- Confirm the reuse skill correctly identifies branch type and applies key-specific rearrangement rules
- Validate that the resulting queue state aligns with documented patterns from H01 trajectory evidence

## Constraints / Guardrails
- Only applicable when exactly two cards of the inspected color exist in the queue
- Requires accurate key-color mapping (K1: B, K2: G, K3: R)
- Does not handle invalid states (e.g., fewer/more than two inspected color cards)

## Output
Queue state transformed according to key-specific rearrangement rules for the automatically determined branch type, consistent with H01 trajectory evidence
