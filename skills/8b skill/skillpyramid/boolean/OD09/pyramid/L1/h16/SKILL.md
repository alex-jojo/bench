---
name: od-od09-h16
description: |
  Applies "CNY 20 off" promotion when condition d is the first true condition in the evaluation sequence
---

# CNY 20 Off Promotion Rule

## Purpose
Applies the "CNY 20 off" promotion specifically when the merchandise subtotal meets the threshold and is evaluated before other conditions.

## When to Use
When condition d (subtotal ≥200) is the first true condition in the sequential evaluation of a-f, and the promotion "CNY 20 off" is intended for this scenario.

## Inputs / Expected Context
- Condition d (subtotal ≥200) must be the first true condition in the evaluation sequence
- Promotion mappings must include d → "CNY 20 off"

## Workflow
[reuse skill: condition-evaluation-sequence | when: conditions a-f are checked in order | provides: first true condition]
1. Retrieve the first true condition from the evaluation sequence
2. If the first true condition is d, apply "CNY 20 off" promotion
3. If the first true condition is not d, do not apply this promotion

## Verification
Confirm "CNY 20 off" is applied only when d is the first true condition in the evaluation sequence. Validate that conditions are checked in the specified order via the referenced skill.

## Constraints / Guardrails
- Only applies when d is the first true condition
- Requires proper condition evaluation order from condition-evaluation-sequence
- Does not handle other promotions (e.g., store-brand items, app orders)

## Output
"CNY 20 off" promotion applied when condition d is the first true condition in the evaluation sequence
