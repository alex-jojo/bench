---
name: od-od01-h07
description: |
  Determines promotion for members with zero prior orders using shared condition evaluation for subtotal (d), store-brand (e), and weekend (f) checks.
---

# OD-od01-h07: Member Promotion Logic

## Purpose
Applies "Double points" promotion to members with zero prior orders, using shared condition evaluation for subtotal (d), store-brand (e), and weekend (f) facts.

## When to Use
When a customer has zero prior orders (a) and is a member (b), and needs promotion determination with shared condition evaluation.

## Inputs / Expected Context
- Fact a: Customer has zero prior orders
- Fact b: Customer is a member
- Fact d: Subtotal ≥ CNY 200
- Fact e: Order includes store-brand item
- Fact f: Order placed on Saturday/Sunday
- Reuse shared condition evaluation for d, e, f

## Workflow
1. Confirm fact a (zero prior orders) and fact b (member) are true.
2. [reuse skill: evaluate-promotion-conditions | when: d, e, f facts are present | provides: promotion based on condition order]
3. If shared evaluation returns "Double points" (from e or f), apply it.
4. If shared evaluation returns default "No promotion", apply it.

## Verification
Confirm "Double points" is applied when a and b are true, and shared evaluation correctly prioritizes conditions d → e → f.

## Constraints / Guardrails
- Requires facts a and b to be true
- Depends on correct implementation of evaluate-promotion-conditions
- Cannot override promotion results from shared evaluation
- Assumes condition order d → e → f is correct for this promotion logic

## Output
The promotion label determined by the shared condition evaluation, or "No promotion" if no conditions apply.
