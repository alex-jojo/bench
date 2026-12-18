---
name: od-od04-h11
description: |
  Evaluates promotion based on order conditions using delegated subtotal threshold check
---

# Promotion Evaluation for Order Conditions

## Purpose
Determines applicable promotion by evaluating order conditions with delegated subtotal threshold check.

## When to Use
When assessing promotions based on order conditions (a, b, e, f) and subtotal threshold (d).

## Inputs / Expected Context
- Order facts: a (first order), b (member), c (app), d (subtotal ≥ 200), e (store-brand), f (weekend)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: "Double points" or continue]
2. If condition a (first order) is true → apply "Double points"
3. Else if condition b (member) is true → apply "CNY 20 off"
4. Else if condition e (store-brand item) is true → apply "Free shipping"
5. Else if condition f (Saturday/Sunday) is true → apply "No promotion"
6. Else apply "No promotion" as default

## Verification
- Confirm "Double points" applies when subtotal ≥ 200 via delegated check
- Validate condition order priority (a > b > e > f)
- Ensure numeric input handling and threshold comparison logic from check-subtotal-threshold

## Constraints / Guardrails
- Delegates subtotal threshold evaluation to check-subtotal-threshold
- Maintains condition evaluation order (a, b, e, f)
- Assumes subtotal is calculated before discounts and shipping
- Does not handle shipping cost evaluations

## Output
Promotion label: "Double points" (via delegation), "CNY 20 off", "Free shipping", or "No promotion"
