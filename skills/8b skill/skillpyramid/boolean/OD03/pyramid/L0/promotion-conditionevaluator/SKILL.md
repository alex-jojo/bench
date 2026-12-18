---
name: Promotion-ConditionEvaluator
description: |
  Evaluates conditions in order to determine the applicable promotion.
---

# Promotion-ConditionEvaluator

## Purpose
Determine the applicable promotion based on evaluated conditions in a specific order.

## When to Use
When evaluating promotions for an order with three conditions and a default.

## Inputs / Expected Context
- Facts a (first order), b (membership), c (app), d (subtotal ≥200), e (store-brand item), f (Saturday).

## Workflow
1. Evaluate condition 1: Check if a OR b is true. If true, apply "Double points".
2. If condition 1 is false, evaluate condition 2: Check if c OR d is true. If true, apply "CNY 20 off".
3. If condition 2 is false, evaluate condition 3: Check if e OR f is true. If true, apply "Free shipping".
4. If all conditions are false, apply "No promotion".

## Verification
Confirm that the first true condition triggers the correct promotion. Ensure all six facts are used once across the three conditions.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Each fact is used exactly once across the three conditions.

## Output
The applicable promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion").
