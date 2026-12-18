---
name: od05-h20
description: |
  Validates "CNY 20 off" promotion when subtotal meets threshold using shared condition evaluation
---

# Promotion Validator for Subtotal Threshold

## Purpose
Confirm "CNY 20 off" promotion when subtotal ≥ CNY 200, using shared condition evaluation logic.

## When to Use
When verifying "CNY 20 off" promotions after ruling out higher-priority conditions.

## Inputs / Expected Context
- `d` (boolean): Subtotal ≥ CNY 200
- Feedback indicating "Double points" was incorrect
- Order details confirming subtotal amount

## Workflow
[reuse skill: condition-priority-evaluator | when: evaluating a/d/f conditions | provides: promotion decision]
1. Confirm evaluator identifies `d` as the first true condition
2. Validate "CNY 20 off" is selected when subtotal ≥200 and higher-priority conditions fail

## Verification
Check evaluator prioritizes subtotal threshold over other conditions, confirming "CNY 20 off" as valid.

## Constraints / Guardrails
- Relies on condition-priority-evaluator for order evaluation logic
- Assumes "Double points" was invalidated by feedback
- Only applies to standalone subtotal conditions

## Output
The promotion label "CNY 20 off" when subtotal ≥200 and conditions are evaluated in priority order
