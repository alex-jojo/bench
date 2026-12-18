---
name: od-od09-h19
description: |
  Determines promotion based on condition order evaluation using a shared condition-checking workflow.
---

# Promotion Decision Maker

## Purpose
Applies the correct promotion by evaluating conditions in sequence using a shared condition-checking workflow.

## When to Use
When determining promotions based on condition priority, with three ordered conditions derived from facts a-f.

## Inputs / Expected Context
- Three conditions (e.g., a+b, d, e) selected from facts a-f.
- A default promotion (e.g., "No promotion") if all conditions are false.
- [reuse skill: condition-order-evaluator | when: conditions are evaluated | provides: first true condition's promotion]

## Workflow
1. Pass the three conditions and default promotion to the condition-order-evaluator.
2. Use its output to select the applicable promotion.
3. Return the promotion result based on the evaluator's determination.

## Verification
Confirm the condition-order-evaluator's output is used to select the promotion, with the default used if no conditions are true.

## Constraints / Guardrails
- Relies on condition-order-evaluator to handle condition priority logic.
- Assumes external rules define promotion-to-condition mappings.
- Does not manage condition evaluation order itself.

## Output
The promotion applied based on the first true condition or the default.
