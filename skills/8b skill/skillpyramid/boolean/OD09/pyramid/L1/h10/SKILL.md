---
name: od-od09-h10
description: |
  Determines promotion based on condition evaluation order using a shared condition-checking workflow.
---

# Promotion Decision Maker

## Purpose
Applies the correct promotion by evaluating conditions in sequence, using a shared condition-checking workflow to ensure consistent priority logic.

## When to Use
When resolving promotions based on ordered conditions (a-f) with a defined evaluation sequence, such as for "Double points" or "CNY 20 off" promotions.

## Inputs / Expected Context
- Three ordered conditions derived from facts a-f (e.g., a+b, d, e)
- A default promotion (e.g., "No promotion") if all conditions are false
- [reuse skill: condition-order-evaluator | when: conditions a-f are evaluated | provides: first true condition's promotion]

## Workflow
1. [reuse skill: condition-order-evaluator | when: conditions a-f are evaluated | provides: first true condition's promotion]
2. Use the evaluator's output to select the applicable promotion
3. Return the determined promotion label (e.g., "Double points", "CNY 20 off", etc.)

## Verification
Confirm the promotion matches the first true condition's mapped result from the evaluator's output.

## Constraints / Guardrails
- Relies on the condition-order-evaluator for condition prioritization logic
- Assumes external mapping between conditions and promotions
- Does not handle condition selection or promotion configuration

## Output
The promotion applied based on the first true condition or the default
