---
name: od-od09-h05
description: |
  Determines promotion for first-time members using shared condition evaluation workflow.
---

# Promotion Decision for First-Time Members

## Purpose
Selects the applicable promotion for first-time members by reusing the shared condition evaluation workflow.

## When to Use
When handling first-time member orders (a ∧ b) with condition-based promotions. Requires three ordered conditions and a default promotion.

## Inputs / Expected Context
- Order facts: a (first-time), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend)
- Three ordered conditions: (a ∧ b), c, d
- Default promotion: "No promotion"

## Workflow
[reuse skill: condition-order-evaluator | when: evaluating promotion conditions | provides: prioritized promotion selection]
1. Pass conditions (a ∧ b), c, d in priority order to the condition-order-evaluator
2. The evaluator applies the first true condition's promotion
3. Default to "No promotion" if all conditions fail

## Verification
Confirm promotion matches first true condition (e.g., "Double points" for a ∧ b) or defaults to "No promotion".

## Constraints / Guardrails
- Conditions must follow priority order: (a ∧ b) > c > d
- Requires valid condition-to-promotion mapping in external rules
- Does not handle promotion eligibility beyond condition checking

## Output
Promotion applied based on first true condition or default "No promotion"
