---
name: OD-od02-h12
description: |
  Applies "Free shipping" promotion when order contains store-brand item (e) or was placed on weekend (f), using shared condition evaluation logic.
---

# OD-od02-h12

## Purpose
Applies "Free shipping" promotion when order contains store-brand item (e) or was placed on weekend (f), using shared condition evaluation logic.

## When to Use
When evaluating promotions for orders meeting e (store-brand item) or f (weekend placement).

## Inputs / Expected Context
- Six boolean facts: a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (weekend).
- Three ordered conditions using facts a, b, c, d, e, f exactly once.

## Workflow
[reuse skill: Condition-Evaluation-Logic | when: e or f | provides: promotion selection]
- The promotion is determined by the first true condition in the shared evaluation logic.
- If the condition involving e or f is met, "Free shipping" is applied as the promotion.
- If all conditions fail, the default "No promotion" is selected.

## Verification
Confirm "Free shipping" when e or f is true, and other conditions are evaluated in order per shared logic.

## Constraints / Guardrails
- Relies on Condition-Evaluation-Logic for ordered condition checking.
- Cannot apply promotion without meeting e or f conditions.

## Output
Promotion label: "Free shipping" if e or f is true, otherwise determined by subsequent conditions or default.
