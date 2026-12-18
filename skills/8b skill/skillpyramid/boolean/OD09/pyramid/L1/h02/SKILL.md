---
name: od-od09-h02
description: |
  Determines promotion based on condition evaluation order using a shared condition-checking workflow.
---

# Promotion Decision Maker

## Purpose
Selects the correct promotion by leveraging a shared condition-evaluation workflow to prioritize the first true condition.

## When to Use
When resolving promotions based on ordered conditions a-f, with a default fallback if no conditions apply.

## Inputs / Expected Context
- Three ordered conditions (e.g., a+b, d, e) selected from facts a-f
- A default promotion (e.g., "No promotion") if all conditions are false
- The customer's order details including membership status and subtotal

## Workflow
[reuse skill: condition-order-evaluator | when: conditions a-f are evaluated | provides: first-true-condition promotion]
Use the result from the condition-order-evaluator to determine the final promotion label.

## Verification
Confirm the promotion selection follows the condition evaluation order, with the default used if no conditions are met.

## Constraints / Guardrails
- Relies on external condition-to-promotion mapping
- Requires conditions to be explicitly ordered in the evaluation workflow
- Cannot handle condition prioritization without the shared evaluation skill

## Output
The promotion label applied to the order based on the first true condition or default
