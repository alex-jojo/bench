# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional promotion selection based on structured order facts

## Possible Strategies
Evaluate three ordered conditions sequentially using available facts, selecting the first matching promotion and defaulting to "No promotion" if none apply

## Retrieved Lessons
- Sequential condition evaluation framework (promotion-evaluation-logic): Conditions must be evaluated in strict order, with the first true condition determining the promotion
- Fact mapping for merchandise subtotal and membership status (OD-od12-h04): First order (a) and subtotal ≥ CNY 200 (d) map to "CNY 20 off" in some cases
- Brand item and order channel correlation (OD-od12-h15): Order via app (c) and subtotal ≥ CNY 200 (d) map to "Free shipping" in some cases

## Execution Checklist
1. Check if condition 1 (a AND b) applies:
   - a = prior_completed_orders = 0 (true)
   - b = membership_status = "Member" (true)
   - If both true, apply "Double points" and stop evaluation

2. If condition 1 fails, check condition 2 (c AND d):
   - c = order_channel = "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (true)
   - If both true, apply "CNY 20 off" and stop evaluation

3. If condition 2 fails, check condition 3 (e AND f):
   - e = product_brands = "Includes a store-brand item" (true)
   - f = order_day = Saturday or Sunday (false)
   - If both true, apply "Free shipping" and stop evaluation

4. If all conditions fail, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict order (a&b > c&d > e&f)
- Default only applies if all three conditions are explicitly false
- Ensure no fact is reused across conditions
- Conflicting condition mappings in retrieved skills may require environment feedback resolution

Current observations and environment feedback always override this skill.