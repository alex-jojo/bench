---
name: od-od09-h07
description: |
  Determines promotion by reusing condition evaluation logic from condition-order-evaluator.
---

# Order Promotion Resolver

## Purpose
Selects the applicable promotion by leveraging a shared condition evaluation workflow.

## When to Use
When determining promotions based on condition priority, with three ordered conditions derived from facts a-f.

## Inputs / Expected Context
- Three conditions (e.g., a+b, d, e) selected from facts a-f.
- A default promotion (e.g., "No promotion") if all conditions are false.

## Workflow
[reuse skill: condition-order-evaluator | when: conditions a-f are evaluated | provides: first true condition's promotion]
1. Pass the three ordered conditions and default promotion to the condition-order-evaluator.
2. Return the promotion result from the evaluator.

## Verification
Confirm the promotion matches the first true condition's mapped result from the evaluator.

## Constraints / Guardrails
- Conditions must follow the specified evaluation order.
- The default promotion is only used when all conditions are false.
- Assumes external mapping between conditions and promotions.

## Output
The promotion applied based on the first true condition or the default.
