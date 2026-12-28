# Promotion Chooser

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order conditions and fact combinations.

## Possible Strategies
Evaluate conditions in order of precedence, applying the first true condition. If none apply, use the default.

## Retrieved Lessons
- cny-20-off-store-brand: Applies "CNY 20 off" when subtotal meets threshold and includes store-brand item.
- OD-od11-h09: Applies "Double points" for first orders via app with sufficient subtotal.
- OD-od11-h16: Applies promotion logic based on order conditions, delegating "CNY 20 off" to reusable rules.

## Execution Checklist
1. Check if condition a (first order) is true: `prior_completed_orders == 0` → false.
2. Check if condition b (member) is true: `membership_status == "Member"` → false.
3. Check if condition c (app) is true: `order_channel == "App"` → false.
4. Check if condition d (subtotal ≥ 200) is true: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → true.
5. Check if condition e (store-brand item) is true: `product_brands == "Store-brand"` → false.
6. Check if condition f (Saturday/Sunday) is true: `order_day in ["Saturday", "Sunday"]` → true.

## Cautions
- Conditions must be evaluated in strict order.
- Use default "No promotion" only when all conditions fail.
- Ensure facts are used exactly once across conditions.