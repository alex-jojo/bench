---
name: OD-od11-h16
description: |
  Evaluate promotion eligibility for member with app order, weekend placement, and CNY 200 subtotal but no store-brand items
---

# Evaluate Promotion Eligibility for Member with App Order

## Purpose
Determine why "No promotion" was applied to an order from a member who used the app, placed on a weekend, and met the CNY 200 subtotal threshold but lacked store-brand items and had prior orders

## When to Use
When analyzing an order with these specific characteristics: member (b), app usage (c), CNY 200+ subtotal (d), weekend placement (f), no store-brand items (¬e), and prior orders (¬a)

## Inputs / Expected Context
- Order metadata (a, b, c, d, e, f)
- [reuse skill: check-merchandise-subtotal-for-cny20-off | when: subtotal check | provides: CNY 200 validation]

## Workflow
1. Confirm membership status (b) and app usage (c)
2. Verify order placement on weekend (f)
3. [reuse skill: check-merchandise-subtotal-for-cny20-off | when: subtotal check | provides: CNY 200 validation]
4. Confirm absence of store-brand items (¬e) and presence of prior orders (¬a)
5. Determine "No promotion" applies as none of the promotion conditions are satisfied

## Verification
Validate that all six facts (a-f) are correctly evaluated and that the promotion rules are applied in the specified order

## Constraints / Guardrails
- Requires explicit verification of all six facts (a-f)
- Must follow strict condition evaluation order from task definition
- Cannot assume any promotion conditions are automatically satisfied

## Output
Confirmation that "No promotion" is correctly applied based on the specific combination of facts present
