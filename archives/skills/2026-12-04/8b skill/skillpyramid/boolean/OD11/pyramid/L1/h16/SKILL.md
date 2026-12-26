---
name: od-od11-h16
description: |
  Evaluates promotions using explicit condition combinations with default fallback, delegating condition evaluation to a shared schema.
---

# Promotion Evaluation with Condition Combinations

## Purpose
Selects a promotion by evaluating specific condition combinations in order, applying the first true condition's mapped promotion, and using a default if none are met.

## When to Use
- Promotions depend on combinations of customer facts (e.g., membership, order channel, subtotal)
- Conditions require explicit truth evaluation of fact combinations
- Default fallback is required for unqualified cases

## Inputs / Expected Context
- Observations: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Condition order: (a AND c) > (b AND d) > (e AND f)
- Promotion mapping: (a AND c) → "Double points", (b AND d) → "CNY 20 off", (e AND f) → "Free shipping"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: (a AND c) OR (b AND d) OR (e AND f) | provides: promotion selection]
2. If all conditions are false, apply default promotion "No promotion"

## Verification
- Confirm first true condition's promotion matches observed label
- Ensure default applies when all conditions are false
- Validate condition order consistency

## Constraints / Guardrails
- Conditions must use all six facts exactly once in combinations
- Promotion mapping must be explicitly defined for each condition
- Default must be distinct from all condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
