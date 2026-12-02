---
name: od-od06-h18
description: |
  Applies "Double points" promotion for new customers using shared condition evaluation logic
---

# Promotion Rule for New Customers

## Purpose
Applies "Double points" promotion when the customer has no prior orders (a). Uses shared condition evaluation logic to determine promotion.

## When to Use
- When evaluating promotions for customers with zero prior orders
- When conditions must be checked in sequence against promotion rules

## Inputs / Expected Context
- Condition a (zero prior orders)
- Default promotion ("No promotion")
- Shared condition evaluation logic from condition-evaluation-logic

## Workflow
1. [reuse skill: condition-evaluation-logic | when: condition a is true | provides: promotion selection]
2. If condition a is true, apply "Double points" promotion
3. If all conditions are false, apply default promotion ("No promotion")

## Verification
- Confirm "Double points" is applied when condition a is true
- Validate condition evaluation sequence matches shared logic
- Ensure default promotion is used when all conditions are false

## Constraints / Guardrails
- Must use shared condition evaluation logic
- Only condition a is explicitly defined here; other conditions are handled by the shared skill
- Feedback rules out "Free shipping" but does not confirm other labels

## Output
The promotion selected by the first true condition or the default promotion
