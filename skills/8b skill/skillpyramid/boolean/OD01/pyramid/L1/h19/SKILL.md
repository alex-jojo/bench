---
name: od-od01-h19
description: |
  Determines promotion based on store-brand item and other conditions using shared evaluation logic
---

# OD-od01-h19 Promotion Evaluation

## Purpose
Identifies the applicable promotion by evaluating store-brand item (e) and other order facts using a shared condition-checking skill.

## When to Use
When determining promotions for orders containing store-brand items, with priority given to specific conditions.

## Inputs / Expected Context
- Fact e: Order includes store-brand item
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact f: Order placed on Saturday or Sunday
- Condition order: d → e → f

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are available | provides: promotion label]

## Verification
Confirm the promotion label matches the first true condition in the evaluation sequence. Validate that "Double points" is applied when store-brand item (e) is true and subtotal (d) is false.

## Constraints / Guardrails
- Must use the shared skill for condition evaluation
- Cannot override the shared skill's condition order
- Only applicable when fact e (store-brand item) is true

## Output
The promotion label determined by the shared skill's condition evaluation, specifically "Double points" when store-brand item (e) is true and subtotal (d) is false.
