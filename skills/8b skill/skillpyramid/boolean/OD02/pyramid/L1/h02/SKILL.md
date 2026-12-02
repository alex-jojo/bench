---
name: od-od02-h02
description: |
  Applies "Free shipping" promotion when weekend condition is first true in shared evaluation sequence
---

# Promotion Decision for Weekend Orders

## Purpose
Applies "Free shipping" promotion when order conditions meet the weekend (f) criterion in the shared condition evaluation sequence.

## When to Use
When evaluating promotions for orders placed on weekends (f), following the shared condition priority order.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: conditions are checked | provides: ordered condition results]
2. Verify the first true condition from evaluation results is f (weekend)
3. If yes, apply "Free shipping" promotion
4. If no conditions are met, apply "No promotion" default

## Verification
Confirm the condition-evaluation-order skill is called first. Validate that "Free shipping" is only applied when f is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Must strictly follow the shared condition evaluation order
- Cannot override condition prioritization
- Requires all six facts to be available for complete evaluation
- Only applies "Free shipping" when f is the first true condition
