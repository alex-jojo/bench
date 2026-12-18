---
name: od-od09-h03
description: |
  Determines the correct promotion by evaluating conditions using a shared condition-order-evaluator skill.
---

# Promotion Selector with Condition Order

## Purpose
Selects the applicable promotion by evaluating three conditions in sequence using a shared condition-order-evaluator skill.

## When to Use
When determining promotions based on condition priority, with three ordered conditions derived from facts a-f.

## Inputs / Expected Context
- Three conditions (e.g., a+b, d, e) selected from facts a-f.
- A default promotion (e.g., "No promotion") if all conditions are false.

## Workflow
1. [reuse skill: condition-order-evaluator | when: conditions a+b, d, e | provides: promotion selection]
2. Returns the promotion determined by the first true condition or the default.

## Verification
Confirm the first true condition's promotion is selected, with the default used if no conditions are true.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- The default promotion is only used when all conditions are false.
- Assumes external rules for promotion-to-condition mapping.

## Output
The promotion applied based on the first true condition or the default.
