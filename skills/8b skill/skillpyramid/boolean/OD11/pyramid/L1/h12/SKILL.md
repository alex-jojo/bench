---
name: od-od11-h12
description: |
  Determines promotion based on condition evaluation and default logic using shared condition-checking framework
---

# Promotion Selection Logic

## Purpose
Applies promotion rules by evaluating ordered conditions and defaulting to "No promotion" when no conditions are met, using a shared condition-evaluation-logic.

## When to Use
When selecting promotions based on customer order characteristics and predefined condition priority.

## Inputs / Expected Context
- Conditions a (first order), b (member), c (app), d (subtotal ≥200), e (store-brand), f (Saturday)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
[reuse skill: condition-evaluation-logic | when: conditions a-f are evaluated | provides: promotion selection]

1. Trigger condition-evaluation-logic with all six conditions
2. Receive promotion label from evaluation result
3. Return the determined promotion label

## Verification
Check that promotion selection follows the documented condition evaluation order and defaults correctly.

## Constraints / Guardrails
- Must use all six conditions exactly once
- Evaluation order is strictly sequential
- Default only applies when all conditions are false
- Promotion-specific logic must be handled separately

## Output
The promotion label based on the first true condition or "No promotion" as default
