---
name: od-od01-h10
description: |
  Applies "Double points" promotion when a customer's first order is placed via the app with a subtotal ≥200. This rule reuses shared condition evaluation logic for subtotal, store-brand, and weekend checks.
---

# OD-od01-h10 Promotion Rule

## Purpose
Applies "Double points" promotion when a customer's first order is placed via the app with a subtotal ≥200. This rule reuses shared condition evaluation logic for subtotal, store-brand, and weekend checks.

## When to Use
When determining promotions for first-time app users with subtotal ≥200, regardless of other conditions.

## Inputs / Expected Context
- Fact a: Customer's first order
- Fact c: Order placed through the app
- Fact d: Subtotal ≥ CNY 200
- Shared condition evaluation for d, e, and f

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are present | provides: promotion based on condition order]
2. If facts a, c, and d are all true, apply "Double points" promotion
3. If any condition conflicts, prioritize the shared evaluation result

## Verification
Confirm "Double points" is applied when a, c, and d are true. Validate shared evaluation handles conflicting conditions.

## Constraints / Guardrails
- Must be used in conjunction with shared condition evaluation
- Cannot override shared evaluation results
- Requires facts a, c, and d to be true for this rule to apply

## Output
"Double points" promotion label when a, c, and d are true. Falls back to shared evaluation results if conditions conflict.
