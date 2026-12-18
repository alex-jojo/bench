---
name: od-od01-h14
description: |
  Determines promotion based on app usage (c) and weekend (f) facts by reusing condition evaluation logic.
---

# OD-od01-h14 Promotion Evaluation

## Purpose
Identifies applicable promotions using app channel (c) and weekend (f) facts through delegated condition evaluation.

## When to Use
When determining promotions for orders placed via app (c) on weekends (f), with subtotal and store-brand conditions handled by a shared evaluation skill.

## Inputs / Expected Context
- Fact c: Order placed through the app
- Fact f: Order placed on Saturday or Sunday
- Fact d: Subtotal ≥ CNY 200 (handled by shared logic)
- Fact e: Store-brand item (handled by shared logic)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are available | provides: promotion label]
2. Uses the first true condition from the shared evaluation to determine promotion
3. Applicable when app channel (c) or weekend (f) facts are true

## Verification
Confirm promotion label comes from the shared condition evaluation skill. Validate that weekend (f) or app (c) facts trigger the correct promotion.

## Constraints / Guardrails
- Requires proper context for d, e, and f facts
- Cannot be used without the shared evaluation skill
- Only applies when app (c) or weekend (f) facts are true
- Preserves original condition evaluation order from shared skill

## Output
Promotion label determined by the shared condition evaluation logic, with app (c) and weekend (f) facts as key triggers.
