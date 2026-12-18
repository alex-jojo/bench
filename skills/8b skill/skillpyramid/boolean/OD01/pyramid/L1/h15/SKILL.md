---
name: od-od01-h15
description: |
  Determines promotion based on order facts using shared condition evaluation
---

# OD-od01-h15 Promotion Evaluation

## Purpose
Applies promotion rules by leveraging shared condition evaluation for subtotal (d), store-brand (e), and weekend (f) facts.

## When to Use
When determining promotions based on order facts d, e, and f through a standardized evaluation process.

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts available | provides: promotion label]
2. Return the promotion label from the shared evaluation logic

## Verification
Confirm promotion label matches the first true condition from evaluate-promotion-conditions. Validate default behavior when all conditions are explicitly false.

## Constraints / Guardrails
- Relies on evaluate-promotion-conditions for condition ordering and logic
- Cannot modify condition evaluation sequence
- Requires proper fact availability for accurate results
- Default only applies when all conditions are explicitly false

## Output
The promotion label determined by the shared condition evaluation, or "No promotion" as default
