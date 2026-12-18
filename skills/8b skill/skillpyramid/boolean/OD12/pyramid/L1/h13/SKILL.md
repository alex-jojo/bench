---
name: OD-od12-h13
description: |
  Applies "CNY 20 off" promotion when a member (b) and order day is Saturday (f), using sequential condition evaluation.
---

# Promotion Application for Member Weekend Orders

## Purpose
Apply "CNY 20 off" promotion when a member places an order on Saturday, prioritizing membership status over first-time order benefits.

## When to Use
When evaluating promotions for customers who are members (fact b) and placed orders on weekends (fact f).

## Inputs / Expected Context
- Customer membership status (fact b)
- Order day (fact f)
- First order status (fact a)
- Predefined condition order: b → f → a

## Workflow
1. [reuse skill: condition-evaluation-in-order | when: b,f,a | provides: condition result]
2. Map the first true condition to "CNY 20 off" promotion.
3. If all conditions fail, default to "No promotion".

## Verification
Confirm "CNY 20 off" is selected when membership (b) is true, overriding first-order (a) and weekend (f) conditions.

## Constraints / Guardrails
- Conditions must follow exact order: b → f → a
- Only facts b, f, and a are used in this specific case
- Default "No promotion" applies only if all conditions are false

## Output
"CNY 20 off" promotion if conditions are met, otherwise "No promotion"
