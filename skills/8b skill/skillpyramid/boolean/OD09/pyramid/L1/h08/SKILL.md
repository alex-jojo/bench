---
name: od-od09-h08
description: |
  Applies "CNY 20 off" promotion when conditions c (app) and d (subtotal ≥200) are met, using the shared condition evaluation sequence
---

# Promotion Application for App Orders with Subtotal ≥200

## Purpose
Applies the "CNY 20 off" promotion when an order is placed via the app (c) and has a subtotal of at least CNY 200 (d), following the shared condition evaluation sequence.

## When to Use
When evaluating promotions for orders that meet both app placement (c) and subtotal ≥200 (d) conditions, as part of the sequential condition-checking workflow.

## Inputs / Expected Context
- Conditions a-f (first order, membership, app, subtotal ≥200, store-brand item, Saturday/Sunday)
- Promotion mappings (e.g., c AND d → CNY 20 off)

## Workflow
[reuse skill: condition-evaluation-sequence | when: c AND d | provides: promotion decision]
If the shared sequence identifies (c AND d) as the first true condition, apply "CNY 20 off". Otherwise, follow the sequence's default behavior.

## Verification
Confirm that "CNY 20 off" is applied only when (c AND d) is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Relies on the shared sequence to enforce condition order.
- Assumes promotion mappings include (c AND d → CNY 20 off).
- Does not handle conditions a, b, e, or f directly.

## Output
The promotion applied based on the shared sequence's evaluation of conditions a-f.
