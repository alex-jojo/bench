---
name: od-od12-h03
description: |
  Determines promotion for instance h03 using condition-evaluation-cny20off skill
---

# Skill Induction for Instance H03

## Purpose
Determine the applicable promotion for an order by reusing the standardized "CNY 20 off" condition evaluation logic.

## When to Use
When evaluating promotions for orders with facts b (membership), c (app), and d (subtotal ≥ CNY 200).

## Inputs / Expected Context
- Membership status (`b`)
- Order placement method (`c`)
- Merchandise subtotal (`d`)

## Workflow
[reuse skill: condition-evaluation-cny20off | when: b, c, d | provides: CNY 20 off eligibility]
If "CNY 20 off" is applied, return that label.
If "CNY 20 off" is not applicable, return "No promotion".

## Verification
Confirm promotion is determined by the reused condition-evaluation-cny20off skill. Validate that no secondary conditions (e.g., store-brand, weekend) are evaluated in this workflow.

## Constraints / Guardrails
- Reuse the standardized condition-evaluation-cny20off skill for promotion logic.
- This skill only handles core promotion determination; secondary conditions are managed by other skills.
- Conditions must be evaluated in strict order: `b` > `c` > `d`.

## Output
Promotion label: "CNY 20 off" if conditions are met, "No promotion" otherwise.
