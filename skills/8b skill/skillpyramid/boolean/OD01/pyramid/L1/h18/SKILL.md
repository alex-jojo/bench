---
name: od-od01-h18
description: |
  Determines promotion based on order facts using standardized condition evaluation from shared skill
---

# OD-od01-h18 Promotion Evaluation

## Purpose
Determines the applicable promotion by reusing standardized condition evaluation logic for order facts f (weekend), d (subtotal ≥200), and e (store-brand).

## When to Use
When evaluating promotions for orders with potential weekend, subtotal, or store-brand triggers.

## Inputs / Expected Context
- Fact f: Order placed on Saturday or Sunday
- Fact d: Merchandise subtotal ≥ CNY 200
- Fact e: Store-brand item included
- Condition evaluation order: d → e → f (as defined in evaluate-promotion-conditions)

## Workflow
[reuse skill: evaluate-promotion-conditions | when: order facts d/e/f are available | provides: promotion determination]
1. Reuse standardized condition evaluation sequence (d → e → f) from shared skill
2. Default to "No promotion" if no conditions apply

## Verification
Confirm promotion selection aligns with the first true condition in the evaluation sequence. Validate default applies when all conditions are false.

## Constraints / Guardrails
- Must use the exact condition order defined in evaluate-promotion-conditions
- Cannot override promotion mapping rules
- Requires proper context about facts d, e, and f

## Output
The promotion label determined by the first true condition in the evaluation sequence, or "No promotion" if none apply
