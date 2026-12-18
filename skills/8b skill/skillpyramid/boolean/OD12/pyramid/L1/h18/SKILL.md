---
name: OD-od12-h18
description: |
  Apply "CNY 20 off" promotion using sequential condition evaluation from a reusable skill
---

# Apply CNY 20 off Promotion

## Purpose
Trigger the "CNY 20 off" promotion when conditions involving app usage or subtotal thresholds are met, using a standardized condition evaluation process.

## When to Use
When evaluating promotions for orders that meet app usage (fact c) or subtotal threshold (fact d) criteria, with conditions evaluated in a predefined order.

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined condition order prioritizing app usage (c) or subtotal thresholds (d).

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: checking promotion eligibility | provides: first true condition result]
2. If the result is "c" (app) or "d" (subtotal ≥200), apply "CNY 20 off" promotion.
3. If no conditions are met, default to "No promotion".

## Verification
Confirm that "CNY 20 off" is applied when app usage or subtotal threshold conditions are met, based on the evaluated sequence.

## Constraints / Guardrails
- Relies on the Condition-Evaluation-In-Order skill for condition ordering.
- Requires facts c and d to be in the prioritized condition sequence.
- Default to "No promotion" if all conditions fail.

## Output
"CNY 20 off" promotion if conditions c or d are met, otherwise "No promotion".
