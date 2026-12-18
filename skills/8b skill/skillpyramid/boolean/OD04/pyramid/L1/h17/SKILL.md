---
name: od-od04-h17
description: |
  Skill for Instance H17 with delegated subtotal threshold evaluation
---

# Instance H17 Promotion Evaluation

## Purpose
Evaluates promotion eligibility based on three conditions and a default, using delegated subtotal threshold checks.

## When to Use
When determining promotions for orders with specific combinations of customer history, app usage, store-brand items, subtotal thresholds, and order days.

## Inputs / Expected Context
- Order details including:
  - Prior order count (a)
  - App usage (c)
  - Subtotal before discounts/shipping (d)
  - Store-brand item presence (e)
  - Order day (Saturday/Sunday) (f)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Check condition 1: [reuse skill: check-subtotal-threshold | when: evaluating d | provides: subtotal ≥ 200]
   - If condition 1 is true, apply "Double points"
2. If condition 1 fails, check condition 2: `c AND e` (app usage + store-brand item)
   - If true, apply "CNY 20 off"
3. If condition 2 fails, check condition 3: `d AND f` (subtotal ≥ 200 + weekend order)
   - If true, apply "Free shipping"
4. If all conditions fail, apply default: "No promotion"

## Verification
- Confirm "Double points" applies when subtotal ≥ 200 (via delegated check)
- Validate "CNY 20 off" for app users with store-brand items
- Ensure "Free shipping" for weekend orders with subtotal ≥ 200
- Default to "No promotion" when none of the conditions are met

## Constraints / Guardrails
- Only evaluates conditions in specified order
- Relies on delegated subtotal check for accuracy
- Assumes proper input validation for numeric values
- Does not handle promotions outside defined conditions

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on condition evaluation
