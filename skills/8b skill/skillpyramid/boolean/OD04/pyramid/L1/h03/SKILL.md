---
name: od-od04-h03
description: |
  Evaluates promotions based on customer order conditions, reusing subtotal threshold logic from check-subtotal-threshold
---

# Order Promotion Evaluation

## Purpose
Determines applicable promotion by evaluating customer order conditions in sequence, delegating subtotal threshold checks to a specialized skill.

## When to Use
When assessing promotions based on order conditions (a, b, d, e, f) and determining the first applicable promotion.

## Inputs / Expected Context
- Order conditions: a (new customer), b (membership), d (subtotal ≥ CNY 200), e (store-brand item), f (weekend)
- Promotion options: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. [reuse skill: check-subtotal-threshold | when: evaluating condition d | provides: subtotal threshold check]
2. If condition a (new customer) is true → apply "Double points" promotion
3. Else if condition d (subtotal ≥ CNY 200) is true → apply "Double points" promotion
4. Else if condition e (store-brand item) is true → apply "CNY 20 off" promotion
5. Else if condition f (weekend) is true → apply "Free shipping" promotion
6. Else → apply "No promotion"

## Verification
- Confirm "Double points" applies when condition a or d is true
- Validate "CNY 20 off" for condition e, "Free shipping" for condition f
- Ensure "No promotion" is used when all conditions are false

## Constraints / Guardrails
- Delegates subtotal threshold evaluation to check-subtotal-threshold
- Evaluates conditions in specified order
- Does not handle membership status (b) or app placement (c) conditions
- Assumes proper input validation for numeric subtotals

## Output
Promotion label: "Double points", "CNY 20 off", "Free shipping", or "No promotion" based on first true condition
