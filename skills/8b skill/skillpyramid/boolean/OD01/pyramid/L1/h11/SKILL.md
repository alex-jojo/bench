---
name: od-od01-h11
description: |
  Applies "Double points" promotion when customer has first order (a) and placed via app (c), delegating to shared condition evaluator for other cases
---

# OD-od01-h11 Promotion Rule

## Purpose
Applies "Double points" promotion when customer has first order (a) and placed via the app (c), using shared condition evaluation for other scenarios.

## When to Use
When determining promotions for customers with first orders placed via the app, where (a AND c) takes precedence over other conditions.

## Inputs / Expected Context
- Fact a: Customer's first order
- Fact c: Order placed through the app
- [reuse skill: evaluate-promotion-conditions | when: d, e, f | provides: promotion label]

## Workflow
1. Check if (a AND c) is true. If yes, apply "Double points" promotion.
2. If (a AND c) is false, delegate to [reuse skill: evaluate-promotion-conditions | when: d, e, f | provides: promotion label] to determine promotion based on d, e, f facts in sequence.
3. If all conditions are false, apply default "No promotion".

## Verification
Confirm "Double points" is applied when (a AND c) is true. Validate shared evaluator handles d, e, f conditions when (a AND c) is false.

## Constraints / Guardrails
- (a AND c) takes precedence over other conditions
- Shared evaluator must be used for d, e, f conditions
- Cannot be used independently of promotion mapping rules

## Output
The promotion label determined by (a AND c) condition or shared evaluator, or default "No promotion" if none apply
