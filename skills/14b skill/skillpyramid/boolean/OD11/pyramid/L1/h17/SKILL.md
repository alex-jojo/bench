---
name: OD-od11-h17
description: |
  Apply "CNY 20 off" promotion when conditions are met via shared evaluation
---

# CNY 20 Off Promotion Application

## Purpose
Apply the "CNY 20 off" promotion when the shared promotion-condition-evaluation skill identifies this promotion as the first applicable based on the customer's order facts.

## When to Use
When the promotion-condition-evaluation skill returns "CNY 20 off" as the selected promotion for the current order.

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand item), f (weekend order)
- The shared promotion-condition-evaluation skill with predefined conditions and promotion mapping

## Workflow
1. [reuse skill: promotion-condition-evaluation | when: promotion selection | provides: promotion label]
2. If the evaluation result is "CNY 20 off", apply this promotion to the order.
3. If the evaluation result is a different promotion, this skill takes no action (other skills handle their respective promotions).

## Verification
Confirm the promotion label matches "CNY 20 off" and that the promotion is applied only when the evaluation explicitly returns this label.

## Constraints / Guardrails
- This skill only acts when the shared evaluation explicitly returns "CNY 20 off".
- The shared promotion-condition-evaluation skill must be available and correctly configured.
- No local condition evaluation logic is implemented in this skill.

## Output
The "CNY 20 off" promotion applied to the order if the shared evaluation returns it as the first applicable promotion.
