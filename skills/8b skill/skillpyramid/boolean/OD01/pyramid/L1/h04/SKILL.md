---
name: od-od01-h04
description: |
  Applies "Double points" promotion when store-brand (e) or subtotal (d) conditions are met via shared evaluation, falling back to no promotion otherwise.
---

# OD-od01-h04: Double Points Promotion Logic

## Purpose
Applies "Double points" promotion when store-brand (e) or subtotal (d) conditions are met through shared condition evaluation, falling back to no promotion otherwise.

## When to Use
When determining if "Double points" applies based on store-brand (e), subtotal (d), or weekend (f) facts, using shared condition evaluation logic.

## Inputs / Expected Context
- Fact d: Merchandise subtotal before discounts and shipping ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday or Sunday
- Reuse shared condition evaluation logic from evaluate-promotion-conditions

## Workflow
1. [reuse skill: evaluate-promotion-conditions | when: check d, e, f | provides: promotion result]
2. If the promotion result is "Double points", apply promotion
3. If the promotion result is "CNY 20 off", "Free shipping", or "No promotion", apply default

## Verification
Confirm "Double points" is applied when store-brand (e) or subtotal (d) conditions are met via shared evaluation, with default fallback otherwise.

## Constraints / Guardrails
- Relies on evaluate-promotion-conditions for condition ordering
- Only applies "Double points" when explicitly triggered by e or d
- Does not handle (b AND f) scenarios

## Output
Promotion label "Double points" when store-brand (e) or subtotal (d) conditions are met via shared evaluation, otherwise default "No promotion"
