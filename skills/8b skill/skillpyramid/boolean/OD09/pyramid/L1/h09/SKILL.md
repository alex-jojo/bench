---
name: od-od09-h09
description: |
  Determines promotion by reusing condition-order-evaluator with conditions a, b, d and default "No promotion".
---

# Promotion Selector for Instance H09

## Purpose
Applies the "Double points" promotion when conditions a (first order), b (membership), or d (subtotal ≥ CNY 200) are met, using a standardized condition evaluation workflow.

## When to Use
For promotion selection in instances where conditions a, b, and d are evaluated in sequence, with "No promotion" as the default.

## Inputs / Expected Context
- Conditions: a (first order), b (membership status is "Member"), d (subtotal ≥ CNY 200)
- Default promotion: "No promotion"
- Observation data for facts a-f

## Workflow
[reuse skill: condition-order-evaluator | when: conditions a, b, d | provides: promotion selection]
- Passes conditions a, b, d and default "No promotion" to the condition-order-evaluator
- Returns the promotion from the evaluator's output

## Verification
Confirm the evaluator returns "Double points" when b is true (as in H09) and "No promotion" when all conditions are false.

## Constraints / Guardrails
- Only evaluates conditions a, b, and d in this specific order
- Requires the condition-order-evaluator skill to be available
- Does not handle other promotions or condition sets

## Output
The promotion applied based on the first true condition from a, b, or d, or "No promotion" if none are true
