---
name: od-od09-h20
description: |
  Determines promotion based on condition evaluation order using a reusable condition-checking workflow.
---

# Promotion Selector

## Purpose
Selects the applicable promotion by evaluating conditions in a predefined order, using a shared condition-checking workflow.

## When to Use
When determining promotions based on condition priority, with three ordered conditions derived from facts a-f.

## Inputs / Expected Context
- Three conditions (e.g., a, b, c) selected from facts a-f.
- A default promotion (e.g., "No promotion") if all conditions are false.

## Workflow
[reuse skill: condition-order-evaluator | when: conditions a, b, c are true | provides: first true condition's promotion]
1. Evaluate the first condition. If true, apply its mapped promotion.
2. If false, evaluate the second condition. If true, apply its mapped promotion.
3. If false, evaluate the third condition. If true, apply its mapped promotion.
4. If all three are false, apply the default promotion "No promotion".

## Verification
Confirm the first true condition's promotion is selected, with the default used if no conditions are true.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- The default promotion is only used when all conditions are false.
- Assumes external mapping of conditions to promotions.

## Output
The promotion applied based on the first true condition or the default.
