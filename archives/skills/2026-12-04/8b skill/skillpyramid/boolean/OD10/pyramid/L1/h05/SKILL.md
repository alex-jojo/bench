---
name: od10-h05
description: |
  Determine promotion for order based on sequential condition evaluation
---

# Promotion Evaluation for Order H05

## Purpose
Select the applicable promotion by evaluating ordered conditions and applying the first true condition's promotion.

## When to Use
When determining promotions for orders with specific customer and order characteristics.

## Inputs / Expected Context
- Customer's first order (fact a)
- Membership status (fact b)
- Order placed through app (fact c)
- Order placed on weekend (fact f)
- Subtotal and item details (for condition validation)

## Workflow
1. [reuse skill: evaluate-conditions-sequentially | when: conditions are ordered | provides: promotion selection]
2. Conditions to evaluate:
   - (a AND b) OR c
   - f
   - (d AND e)
3. Default promotion: "No promotion"
4. Apply first true condition's promotion

## Verification
- Confirm promotion matches first true condition or default
- Validate condition order impacts promotion selection

## Constraints / Guardrails
- Conditions must be explicitly ordered
- Each condition must map to a unique promotion
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default
