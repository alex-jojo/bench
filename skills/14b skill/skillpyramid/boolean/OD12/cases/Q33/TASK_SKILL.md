# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions against order facts.

## Possible Strategies
1. Parse order facts against conditions a-f using the defined truth values
2. Evaluate conditions in strict sequence: 
   - Condition 1: a AND b → "Double points"
   - Condition 2: c AND d → "CNY 20 off"
   - Condition 3: e AND f → "Free shipping"
3. Apply the first true condition's promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict sequence with no backtracking after a true condition is found
- From **OD-od12-h12**: Observed that conditions are ordered as (a AND b) → (c AND d) → (e AND f) with explicit fallback to "No promotion"
- From **OD-od12-h04**: Confirmed that "CNY 20 off" requires both a (first order) and d (subtotal ≥ 200), but a is false here

## Execution Checklist
1. Check if condition 1 (a AND b) is true:
   - a: prior_completed_orders = 2 → false
   - b: membership_status = "Regular customer" → false
   - Condition 1 fails

2. Check if condition 2 (c AND d) is true:
   - c: order_channel = "Website" → false
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 → true
   - Condition 2 fails (requires both c and d to be true)

3. Check if condition 3 (e AND f) is true:
   - e: product_brands = "Third-party brands only" → false
   - f: order_day = "Wednesday" → false
   - Condition 3 fails

4. Apply default "No promotion" since all conditions failed

## Cautions
- Membership status "Regular customer" explicitly negates condition b
- Order channel "Website" negates condition c
- Third-party brands explicitly negate condition e
- Default promotion should only be applied when all three conditions are explicitly false
- Conditions must be evaluated in the exact sequence defined (1 → 2 → 3)

Current observations and environment feedback always override this skill.