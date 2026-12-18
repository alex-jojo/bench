---
name: od-od04-h16
description: |
  Evaluates promotion eligibility using delegated subtotal threshold check for "Double points" promotion
---

# Promotion Eligibility Evaluation

## Purpose
Determines applicable promotion based on order conditions using delegated subtotal threshold evaluation for "Double points" promotion.

## When to Use
When assessing promotions based on customer order characteristics and merchandise subtotal for "Double points" eligibility.

## Inputs / Expected Context
- Customer order data including: 
  - First order status (a)
  - Membership status (b)
  - App placement (c)
  - Merchandise subtotal (d)
  - Store-brand items (e)
  - Order day (f)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: double points eligibility]
2. If condition d is satisfied, apply "Double points" promotion.
3. If condition d is not satisfied, evaluate remaining conditions in order.
4. If all conditions are false, apply default "No promotion".

## Verification
- Confirm "Double points" is applied when subtotal ≥ CNY 200.
- Validate condition evaluation order and default fallback logic.

## Constraints / Guardrails
- Relies on delegated subtotal evaluation from check-subtotal-threshold.
- Maintains original condition evaluation order and workflow.
- Assumes proper input validation from calling context.

## Output
Promotion label: "Double points" if condition d is met, otherwise evaluates remaining conditions or defaults to "No promotion".
