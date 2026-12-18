---
name: condition-order-evaluator
description: |
  Evaluates three conditions in sequence, applying the first true condition's promotion.
---

# Condition Order Evaluator

## Purpose
Selects the applicable promotion by evaluating three conditions in a predefined order, returning the first true condition's result.

## When to Use
When determining promotions based on condition priority, with three ordered conditions derived from facts a-f.

## Inputs / Expected Context
- Three conditions (e.g., a+b, d, e) selected from facts a-f.
- A default promotion (e.g., "No promotion") if all conditions are false.

## Workflow
1. Evaluate the first condition. If true, apply its mapped promotion.
2. If false, evaluate the second condition. If true, apply its mapped promotion.
3. If false, evaluate the third condition. If true, apply its mapped promotion.
4. If all three are false, apply the default promotion.

## Verification
Confirm the first true condition's promotion is selected, with the default used if no conditions are true.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- The default promotion is only used when all conditions are false.
- Does not handle promotion-to-condition mapping; assumes external rules.

## Output
The promotion applied based on the first true condition or the default.

[reuse skill: condition-order-evaluator | when: condition evaluation needed | provides: sequential condition prioritization]
