---
name: od-od09-h01
description: |
  Determines promotion by reusing the shared condition evaluation workflow for sequential condition checking.
---

# Promotion Decision Maker

## Purpose
Selects the applicable promotion by leveraging the shared condition evaluation workflow to prioritize conditions.

## When to Use
When resolving promotions based on condition priority, with three ordered conditions derived from facts a-f.

## Inputs / Expected Context
- Three conditions (e.g., a+b, d, e) selected from facts a-f.
- A default promotion (e.g., "No promotion") if all conditions are false.

## Workflow
1. [reuse skill: condition-order-evaluator | when: conditions are evaluated | provides: first true condition's promotion]
2. Returns the promotion determined by the evaluator's logic.

## Verification
Confirm the evaluator's output matches the first true condition's mapped promotion, with the default used if no conditions are true.

## Constraints / Guardrails
- Conditions must follow the evaluator's specified order.
- The default promotion is only used when all conditions are false.
- Assumes external rules map conditions to promotions.

## Output
The promotion applied based on the first true condition or the default.
