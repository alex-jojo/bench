---
name: od-od04-h07
description: |
  Evaluates promotions based on order conditions, delegating subtotal threshold checks to a dedicated skill
---

# Promotion Evaluation for Order Conditions

## Purpose
Determines the applicable promotion by evaluating order conditions in sequence, delegating subtotal threshold checks to a specialized skill.

## When to Use
When assessing promotions based on order characteristics like first-time status, membership, subtotal, store-brand items, and order day.

## Inputs / Expected Context
- Order details including subtotal, membership status, app usage, store-brand items, and order day
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: "Double points" promotion]
2. If condition d (subtotal ≥ CNY 200) is met and it's the first true condition, apply "Double points" promotion
3. If condition e (store-brand item) is met and it's the first true condition, apply "CNY 20 off" promotion
4. If condition f (Saturday/Sunday order) is met and it's the first true condition, apply "Free shipping" promotion
5. If none of the conditions are met, apply "No promotion"

## Verification
- Confirm "Double points" is applied when subtotal ≥ CNY 200 (via delegated check)
- Validate "CNY 20 off" for store-brand items
- Ensure "Free shipping" is applied for weekend orders
- Confirm "No promotion" when no conditions are met

## Constraints / Guardrails
- Delegates subtotal threshold evaluation to check-subtotal-threshold skill
- Evaluates conditions in specified order
- Only applies first true condition in sequence
- Assumes subtotal is calculated before discounts and shipping

## Output
Promotion label: "Double points" (for d), "CNY 20 off" (for e), "Free shipping" (for f), or "No promotion" (default)
