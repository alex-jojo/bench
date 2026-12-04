# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate structured conditions to determine the correct promotion label for an order, prioritizing specific rule combinations over defaults.

## Possible Strategies
Evaluate conditions in order of priority, checking for combinations of facts that match known promotion rules. If no conditions match, apply the default "No promotion".

## Retrieved Lessons
- **OD-od10-h03** confirms that the combination of e (store-brand item) and d (subtotal ≥ CNY 200) triggers "CNY 20 off".
- **OD-od10-h10** shows that when d (subtotal ≥ CNY 200) is false, the default "No promotion" applies even if other factors like b (Member), e (store-brand item), and f (weekend) are true.
- **OD-od10-h15** demonstrates that a (first order) and d (subtotal ≥ CNY 200) together trigger "Double points".

## Execution Checklist
1. Parse order facts into variables a-f:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (false)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday or Sunday (false)
   
2. Evaluate conditions in order:
   - **Condition 1:** Check if d and e are both true (CNY 200 subtotal + store-brand item) → "CNY 20 off" (not met, d is false)
   - **Condition 2:** Check if a and d are both true (first order + CNY 200 subtotal) → "Double points" (not met, d is false)
   - **Condition 3:** Check if b, e, and f are all true (Member + store-brand item + weekend) → "Free shipping" (not met, f is false)
   
3. If none of the three conditions are met, apply the default "No promotion".

## Cautions
- Conditions must be evaluated in strict order; earlier conditions override later ones.
- The default "No promotion" is only used when all three conditions explicitly fail.
- The membership status "Member" must be distinguished from "Regular customer" (which would make b false).

Current observations and environment feedback always override this skill.