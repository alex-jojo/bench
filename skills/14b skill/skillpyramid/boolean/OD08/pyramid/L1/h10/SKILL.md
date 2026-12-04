---
name: od-od08-h10
description: |
  **Skill for Instance H10** with promotion logic delegated to shared evaluation
---

# Evaluate Conditions for H10 Promotion

## Purpose
Determine the correct promotion for Instance H10 by evaluating ordered conditions using a shared evaluation pattern.

## When to Use
When processing an order for Instance H10 where the customer is a Member (`b`) and placed the order via the App (`c`).

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app order), d (subtotal ≥ CNY200), e (store-brand item), f (weekend order)
- Three ordered conditions specific to H10:
  1. (b AND c) → "CNY 20 off"
  2. (d) → "Free shipping"
  3. (e OR f) → "Double points"
- Default promotion: "No promotion"

## Workflow
[reuse skill: evaluate-conditions-and-apply-promotion | when: evaluating ordered conditions for H10 | provides: apply first matching promotion or default]

## Verification
Confirm that "CNY 20 off" is applied when `b` and `c` are true, and other conditions are false, aligning with the observed correct label.

## Constraints / Guardrails
- All six facts must be used exactly once across the three conditions.
- The order of conditions is critical: (b AND c) must be checked first.
- If `b` and `c` are true, "CNY 20 off" must override other conditions.

## Output
The applied promotion label ("CNY 20 off", "Free shipping", "Double points", or "No promotion").
