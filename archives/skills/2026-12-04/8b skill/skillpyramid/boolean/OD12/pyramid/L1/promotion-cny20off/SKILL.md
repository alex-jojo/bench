---
name: promotion-cny20off
description: |
  Applies the "CNY 20 off" promotion by reusing condition evaluation logic for b, c, d.
---

# Promotion CNY 20 Off

## Purpose
Determine when to apply the "CNY 20 off" promotion using a shared condition evaluation skill for b, c, d.

## When to Use
When evaluating promotions for an order, check conditions b (membership), c (app), and d (subtotal ≥ CNY 200) in priority order using a reusable skill.

## Inputs / Expected Context
- Customer membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: check b, c, d | provides: promotion result]
2. Return the result from the reused skill.

## Verification
Confirm the promotion is applied when any of the first three conditions (`b`, `c`, `d`) are true and evaluated before others. Validate that the promotion is not applied if all three are false.

## Constraints / Guardrails
- Conditions must be evaluated in strict order: `b` > `c` > `d`.
- This skill delegates to a shared condition evaluation skill for b, c, d.
- Store-brand items (`e`) and weekend orders (`f`) are not evaluated in this logic.

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
