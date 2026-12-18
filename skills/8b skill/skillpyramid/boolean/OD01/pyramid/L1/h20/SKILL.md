---
name: od-od01-h20
description: |
  Applies "CNY 20 off" promotion for first-time orders using shared condition evaluation logic
---

# OD-od01-h20 Promotion Evaluation

## Purpose
Determines promotion for first-time orders (a = true) using shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) facts.

## When to Use
When evaluating promotions for a customer's first order (a = true) that may also meet conditions involving subtotal (d), store-brand (e), or weekend (f).

## Inputs / Expected Context
- Fact a: Customer's first order (a = true)
- Fact d: Merchandise subtotal ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday/Sunday
- Condition order: d → e → f (as defined in shared logic)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are available | provides: promotion based on condition order]
2. If a = true and the shared logic returns "No promotion", apply "CNY 20 off" as the default promotion for first-time orders.

## Verification
Confirm "CNY 20 off" is applied when a = true and shared logic yields "No promotion". Validate shared logic handles d, e, f conditions correctly.

## Constraints / Guardrails
- Only applies when a = true
- Shared logic must first evaluate d, e, f before applying this promotion
- Cannot override shared logic results when conditions are met

## Output
Promotion label "CNY 20 off" for first-time orders (a = true) when shared logic yields "No promotion".
