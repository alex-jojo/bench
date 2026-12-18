---
name: od-od01-h01
description: |
  Determines promotion using shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) facts.
---

# OD-od01-h01 Promotion Evaluation

## Purpose
Determines the applicable promotion by leveraging shared condition evaluation logic for subtotal (d), store-brand (e), and weekend (f) facts.

## When to Use
When assessing promotions for orders containing facts d (subtotal ≥200), e (store-brand), and f (Saturday/Sunday) in a specific evaluation sequence.

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Condition order: d → e → f (as defined in evaluate-promotion-conditions)

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d/e/f facts present | provides: condition order evaluation]
2. Return the promotion label determined by the shared condition evaluation

## Verification
Confirm the promotion label matches the first true condition from the shared evaluation logic. Validate default applies when all conditions are false.

## Constraints / Guardrails
- Relies on evaluate-promotion-conditions for condition ordering
- Cannot be used independently of promotion mapping rules
- Requires all three facts (d, e, f) to be evaluated in sequence
- Must use the exact condition order defined in the shared skill

## Output
The promotion label determined by the shared condition evaluation, or "No promotion" if none apply
