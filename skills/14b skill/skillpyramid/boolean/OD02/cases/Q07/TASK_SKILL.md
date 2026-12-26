# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using the six facts (a-f) to determine the first matching promotion, defaulting to "No promotion" if none apply.

## Possible Strategies
Evaluate conditions in sequence using the following structure:
1. Check if a (first order) AND d (subtotal ≥ 200) → "CNY 20 off"
2. Check if c (app) AND e (store-brand item) → "Double points"
3. Check if e (store-brand item) AND f (weekend) → "Free shipping"
Default to "No promotion" if all conditions are false.

## Retrieved Lessons
- From OD-od02-h07: When a (first order) and d (subtotal ≥ 200) are true, "CNY 20 off" applies. This condition takes precedence over others.
- From OD-od02-h09: When c (app) and d (subtotal ≥ 200) are true, "Double points" applies. However, d is false in this case.
- From ordered-condition-promotion-evaluation: Conditions must be evaluated in the exact predefined order, with the default only used if all conditions are explicitly false.

## Execution Checklist
1. Map order facts to a-f variables:
   - a = prior_completed_orders == 0 → TRUE
   - b = membership_status == "Member" → FALSE
   - c = order_channel == "App" → TRUE
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 → FALSE
   - e = product_brands includes store-brand → TRUE
   - f = order_day is Saturday/Sunday → FALSE

2. Evaluate conditions in sequence:
   - Condition 1: a AND d → TRUE AND FALSE = FALSE
   - Condition 2: c AND e → TRUE AND TRUE = TRUE → Apply "Double points"
   - Condition 3: Not evaluated as Condition 2 is true

3. Select first matching promotion:
   - "Double points" is selected as Condition 2 is true

## Cautions
- Requires accurate mapping of conditions to labels not explicitly provided in task definition
- If conditions are ordered differently (e.g., e AND f first), the result may vary
- The default "No promotion" is only used if all three conditions are explicitly false

Current observations and environment feedback always override this skill.