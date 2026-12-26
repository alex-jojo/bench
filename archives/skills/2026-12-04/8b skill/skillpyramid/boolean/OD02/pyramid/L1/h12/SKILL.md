---
name: od-od02-h12
description: |
  Applies "Free shipping" promotion when order is placed on Saturday/Sunday, using shared condition evaluation logic
---

# Promotion Determination for Weekend Orders

## Purpose
Applies "Free shipping" promotion when order is placed on weekends (Saturday/Sunday) using shared condition evaluation logic.

## When to Use
When evaluating promotions for orders placed on weekends (Saturday/Sunday) with no other qualifying conditions.

## Inputs / Expected Context
- f: Order placed on Saturday (fact f)
- a: First order status
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- b: Membership status
- c: App channel usage

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions are evaluated | provides: condition result]
2. If the first true condition is f (weekend order) and no higher-priority conditions (d/e) are met:
   - Apply "Free shipping" promotion
3. Else:
   - Use original promotion logic based on condition met

## Verification
Confirm condition-evaluation-order is called first. Validate "Free shipping" is applied only when f is the first true condition and higher-priority conditions (d/e) are false.

## Constraints / Guardrails
- Must use shared condition-evaluation-order for condition checking
- Cannot override promotion logic from condition-evaluation-order
- Requires all six facts for complete evaluation
- Only applies when f is the first true condition and higher-priority conditions are false
