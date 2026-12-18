---
name: OD-od12-h07
description: |
  Apply "CNY 20 off" promotion for members when no higher-priority conditions override.
---

# Apply CNY 20 off for Members

## Purpose
Grant "CNY 20 off" promotion to members when no higher-priority conditions (subtotal, store-brand, weekend) are met.

## When to Use
When evaluating promotions for orders where the customer is a member (fact **b**) and no other conditions (d, e, f) are true.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: facts a-f | provides: first true condition]
2. If the first true condition is **b**, apply "CNY 20 off".
3. If no conditions are true, default to "No promotion".

## Verification
Confirm "CNY 20 off" is applied when **b** is the first true condition, otherwise default to "No promotion".

## Constraints / Guardrails
- Only valid when **b** is the first true condition in the evaluation sequence.
- Cannot override promotions from higher-priority conditions (d, e, f).

## Output
"CNY 20 off" if **b** is the first true condition, otherwise "No promotion".
