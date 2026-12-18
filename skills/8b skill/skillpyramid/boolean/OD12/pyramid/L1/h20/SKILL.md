---
name: OD-od12-h20
description: |
  Apply "Free shipping" if the order includes a store-brand item and was placed on a weekend.
---

# OD-od12-h20

## Purpose
Determine the promotion based on the order conditions, applying "Free shipping" when applicable.

## When to Use
When evaluating promotions based on sequential condition checks with facts a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), and f (weekend).

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate.

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: e AND f, d, c | provides: first true condition]
2. If the first true condition is "e AND f", apply "Free shipping".
3. If all conditions are false, apply "No promotion".

## Verification
Confirm the promotion is applied based on the first true condition in the ordered list.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Each fact (a-f) is used exactly once across the three conditions.
- The default "No promotion" applies only if all conditions are false.

## Output
The result of the first true condition or "No promotion" if all conditions fail.
