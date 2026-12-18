---
name: condition-evaluation-in-order
description: |
  A reusable capability to sequentially evaluate conditions and return the first true condition's result.
---

# Condition Evaluation in Order

## Purpose
Determine the first true condition from a predefined sequence of facts (a-f) to trigger a promotion.

## When to Use
When evaluating promotions based on sequential condition checks with facts a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), and f (weekend).

## Inputs / Expected Context
- A set of six facts (a-f) with boolean values.
- A predefined order of conditions to evaluate.

## Workflow
1. Check the first condition in the ordered list. If true, return its result.
2. If false, proceed to the next condition in the sequence.
3. Continue until a true condition is found or all conditions are exhausted.
4. If all conditions are false, return the default "No promotion".

[reuse skill: condition-evaluation-in-order | when: sequential condition checks | provides: first true condition result]

## Verification
Confirm the first true condition in the ordered list is selected and mapped to the appropriate promotion.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Each fact (a-f) is used exactly once across the three conditions.
- The default "No promotion" applies only if all conditions are false.

## Output
The result of the first true condition or "No promotion" if all conditions fail.
