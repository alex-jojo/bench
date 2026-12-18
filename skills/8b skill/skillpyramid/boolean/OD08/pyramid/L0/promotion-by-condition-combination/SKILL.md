---
name: promotion-by-condition-combination
description: |
  Determines promotions based on condition combinations and evaluation order, reusing specific condition logic from OD-od08-h02.
---

# Promotion by Condition Combination

## Purpose
Applies promotions based on a prioritized evaluation of three conditions and a default. The first true condition determines the promotion, with specific condition logic delegated to OD-od08-h02.

## When to Use
When evaluating an order's eligibility for promotions using a set of conditions in a defined order, with specific condition logic delegated to OD-od08-h02.

## Inputs / Expected Context
- Three conditions (a, c, d, e, f) covering all six facts once.
- A default promotion if all conditions are false.

## Workflow
1. **Check Condition 1 (a):** If the customer's first order is true, apply "Double points".
2. **[reuse skill: OD-od08-h02 | when: conditions c and d are evaluated | provides: CNY 20 off logic]** 
3. **Check Condition 3 (e or f):** If the order includes a store-brand item or was placed on weekend, apply "Free shipping".
4. **Default:** If all conditions are false, apply "No promotion".

## Verification
- Confirm the first true condition triggers the correct promotion.
- Validate that the default applies when all conditions are false.

## Constraints / Guardrails
- Conditions must be evaluated in the specified order.
- Each fact (a, b, c, d, e, f) is used exactly once across the three conditions.
- No overlapping conditions in the evaluation sequence. Reuse of OD-od08-h02 logic preserves condition-specific promotion logic for c and d.

## Output
The promotion applied based on the first true condition or the default.
