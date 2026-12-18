---
name: od-od01-h09
description: |
  Determines promotion based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks.
---

# OD-od01-h09 Promotion Decision

## Purpose
Applies promotion rules based on order facts by reusing shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) checks while incorporating task-specific context.

## When to Use
When determining promotions for orders that include facts d (subtotal ≥200), e (store-brand), and f (Saturday/Sunday) in a specific evaluation sequence, along with additional context like membership status (b) and first-order status (a).

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Fact a: First order
- Fact b: Member status
- Fact c: App placement

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts | provides: promotion decision]
2. Apply promotion label returned by the shared condition evaluation skill.

## Verification
Confirm promotion selection matches the output of the shared condition evaluation logic. Validate that task-specific context (a, b, c) does not override the promotion decision.

## Constraints / Guardrails
- Must use the shared condition evaluation skill for d, e, f
- Cannot override promotion mapping rules from the shared skill
- Conditions must be evaluated in the specified order (d → e → f)
- Default is only used when all conditions are false

## Output
The promotion label determined by the shared condition evaluation logic, or "No promotion" if none apply.
