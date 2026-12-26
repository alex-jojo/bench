# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order using sequential condition checks based on six boolean facts (a-f), mapping to one of four promotions.

## Possible Strategies
1. Parse order facts into boolean variables (a-f)
2. Evaluate conditions in strict sequential order:
   - Condition 1: a (first order) AND d (subtotal ≥ 200) → "CNY 20 off"
   - Condition 2: b (member) AND c (app) → "Double points"
   - Condition 3: e (store-brand item) OR f (weekend) → "Free shipping"
3. If all conditions false, apply "No promotion"

## Retrieved Lessons
- From **OD-od12-h04**: When a (first order) and d (subtotal ≥ 200) are both true, "CNY 20 off" applies. This is confirmed by trajectory H04 with `prior_completed_orders = 0` and `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218`.
- From **OD-od12-h02**: When b (member) and c (app) are both true, "CNY 20 off" applies. However, this condition would only trigger if Condition 1 (a AND d) is false.
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict order, with each condition using unique fact combinations not overlapping with earlier conditions.

## Execution Checklist
1. **Check Condition 1**: Is this the customer's first order (a = true) AND is the subtotal ≥ CNY 200 (d = true)?
   - In this case: a = true (prior_completed_orders = 0), d = true (218 ≥ 200) → Apply "CNY 20 off"
2. **If Condition 1 false**: Check Condition 2: Is the customer a Member (b = true) AND placed the order through the app (c = true)?
   - This case would not reach this step as Condition 1 is true
3. **If Condition 2 false**: Check Condition 3: Does the order include a store-brand item (e = true) OR was it placed on weekend (f = true)?
   - This case would not reach this step as Condition 1 is true
4. **If all conditions false**: Apply "No promotion"

## Cautions
- **Condition Order Matters**: The first true condition determines the promotion. Never skip conditions.
- **Fact Uniqueness**: Each of the six facts (a-f) must be used exactly once across the three conditions.
- **Default Only When All Conditions Fail**: "No promotion" applies only when none of the three conditions are met.

Current observations and environment feedback always override this skill.