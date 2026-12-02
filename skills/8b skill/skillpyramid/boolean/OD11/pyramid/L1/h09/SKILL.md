---
name: od-od11-h09
description: |
  Evaluates promotion for an order meeting facts a, c, d, e, and f using the condition-order-prioritization-schema.
---

# Order Promotion Evaluation (h09)

## Purpose
Selects a promotion for an order meeting specific customer facts using a prioritized condition schema.

## When to Use
- Orders with facts a (first order), c (app), d (subtotal ≥200), e (store-brand), and f (weekend)
- Promotion selection requires condition prioritization and default fallback

## Inputs / Expected Context
- Observations: a, c, d, e, f
- Condition order: d > f > e
- Promotion mapping: d → "CNY 20 off", f → "Free shipping"

## Workflow
1. [reuse skill: condition-order-prioritization-schema | when: a, c, d, e, f | provides: promotion selection]
2. Evaluate conditions in specified order
3. Apply first true condition's mapped promotion
4. Validate against feedback to confirm correctness

## Verification
- Confirm promotion matches observed label (not "No promotion")
- Ensure conditions are evaluated in specified order
- Check default fallback if all conditions are false

## Constraints / Guardrails
- Conditions must use facts a, c, d, e, f exactly once
- Promotion mapping must explicitly define condition-to-label relationships
- Default "No promotion" must be distinct from condition mappings
- Condition order determines outcome, not individual fact truth

## Output
Selected promotion label from: ["Double points", "CNY 20 off", "Free shipping", "No promotion"]
