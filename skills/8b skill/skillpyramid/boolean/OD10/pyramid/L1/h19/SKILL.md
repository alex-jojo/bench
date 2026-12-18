---
name: od-od10-h19
description: |
  Determines promotion when all three conditions (a, d, f) are false, defaulting to "No promotion" and validating "Free shipping" inapplicability.
---

# Promotion Decision for Default Case

## Purpose
Identify the correct promotion when all three conditions (prior orders 0, subtotal ≥200, weekend) are false, defaulting to "No promotion" and validating "Free shipping" inapplicability.

## When to Use
- When all three conditions (a, d, f) are explicitly false
- When verifying default promotion behavior
- When confirming invalidity of "Free shipping" in specific scenarios

## Inputs / Expected Context
- Three ordered conditions: (a) first order, (d) subtotal ≥200, (f) weekend
- Default promotion value "No promotion"
- Fact state confirming all three conditions are false

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions a, d, f are evaluated | provides: promotion decision]
2. Confirm "Free shipping" is invalid based on condition failures
3. Apply default promotion "No promotion" when all conditions fail

## Verification
- Confirm "Free shipping" is ruled out as an invalid option
- Validate "No promotion" is applied when all conditions are false
- Ensure conditions are checked in the specified order (a → d → f)

## Constraints / Guardrails
- Requires explicit confirmation all three conditions are false
- Cannot handle cases where any condition is true
- Must use "No promotion" as the default when conditions fail
- Cannot validate other promotions like "Double points" or "CNY 20 off"

## Output
The promotion label determined by the default behavior when all conditions (a, d, f) are false
