---
name: od-od02-h13
description: |
  Applies promotions based on condition evaluation results from shared logic
---

# Promotion Decision with Condition Evaluation

## Purpose
Applies promotions based on customer order characteristics using a standardized condition evaluation order.

## When to Use
When determining promotions for orders with specific customer and transaction attributes.

## Inputs / Expected Context
- a: First order status
- b: Membership status
- c: App channel usage
- d: Subtotal ≥ CNY 200
- e: Store-brand item inclusion
- f: Weekend order placement

## Workflow
1. [reuse skill: condition-evaluation-order | when: evaluating conditions | provides: first true condition]
2. Based on the first true condition from step 1:
   - If d → apply "CNY 20 off"
   - If e → apply "Free shipping"
   - If f → apply "Free shipping"
   - If a → apply "Double points"
   - If b → apply "Double points"
   - If c → apply "Double points"
   - If no conditions met → apply "No promotion" default

## Verification
Confirm promotion mapping aligns with condition evaluation results. Validate that "CNY 20 off" is only applied when d is first true.

## Constraints / Guardrails
- Must use exact condition-to-promotion mapping from shared evaluation
- Cannot modify condition prioritization
- Requires all six facts to be available for complete evaluation
- "Free shipping" applies to both e and f conditions
