---
name: od-od12-h16
description: |
  Applies "CNY 20 off" promotion when condition-evaluation-cny20off identifies fact d (subtotal ≥ CNY 200) as the first true condition in the prioritized sequence.
---

# Skill for Instance H16 (CNY 20 off Promotion)

## Purpose
Determine if the "CNY 20 off" promotion applies by reusing the shared condition-evaluation logic for fact prioritization (b > c > d).

## When to Use
When evaluating promotions for an order where the "CNY 20 off" rule is triggered by fact d (subtotal ≥ CNY 200) being the first true condition in the prioritized sequence.

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)
- Store-brand item presence (`e`)
- Weekend order (`f`)

## Workflow
1. [reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: promotion eligibility]
2. Return the promotion label provided by the shared skill.

## Verification
- Ensure the reuse skill correctly identifies "CNY 20 off" when fact d is true and prioritized over other conditions.
- Confirm the promotion is not applied if all three conditions (b, c, d) are false.

## Constraints / Guardrails
- Relies on the shared condition-evaluation-cny20off skill for priority logic (b > c > d).
- Store-brand items (`e`) and weekend orders (`f`) are not evaluated in this logic.
- This skill assumes the shared skill correctly handles condition prioritization.

## Output
Promotion label: "CNY 20 off" if any of the first three conditions are true; otherwise "No promotion".
