---
name: OD-od12-h11
description: |
  Determines "CNY 20 off" promotion eligibility by delegating condition evaluation to a shared skill.
---

# Promotion Eligibility for "CNY 20 off"

## Purpose
Evaluate promotion eligibility for "CNY 20 off" by reusing a shared condition evaluation skill.

## When to Use
When determining promotion eligibility for an order, delegate condition evaluation to the shared skill.

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: promotion label]
2. Return the promotion label from the shared skill.

## Verification
Confirm the promotion label matches the shared skill's output for the given conditions.

## Constraints / Guardrails
- Delegates condition evaluation to the shared skill; does not reimplement logic.
- Assumes inputs (`b`, `c`, `d`) are valid and correctly provided.
- Does not handle store-brand items (`e`) or weekend orders (`f`) as these are excluded from the shared skill's scope.

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
