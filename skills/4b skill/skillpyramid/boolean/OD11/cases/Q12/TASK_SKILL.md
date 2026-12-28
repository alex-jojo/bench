# Promotion Chooser (OD-od11)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on specific conditions, applying the first true condition in order. If none are true, default to "No promotion".

## Possible Strategies
1. Check if the order is a first order or the customer is a member (a or b). If true, apply "Double points".
2. Check if the order was placed via the app (c) and has a subtotal ≥ CNY 200 (d). If true, apply "CNY 20 off".
3. Check if the order includes a store-brand item (e) and was placed on a weekend (f). If true, apply "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od11-h01**: Ensures conditions are evaluated in order, with "CNY 20 off" applied for store-brand items and sufficient subtotal.
- **cny-20-off-store-brand**: Applies "CNY 20 off" when both subtotal ≥ CNY 200 and store-brand item are true.
- **OD-od11-h16**: Validates condition priority and fallback to "No promotion" when all conditions fail.

## Execution Checklist
1. **Check if a (first order) or b (member) is true**:
   - a = prior_completed_orders = 0? No (2)
   - b = membership_status = "Member"? No ("Regular customer")
   - **Result**: False → Skip to next condition.

2. **Check if c (app) and d (subtotal ≥ CNY 200) are true**:
   - c = order_channel = "App"? Yes
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200? No (86)
   - **Result**: False → Skip to next condition.

3. **Check if e (store-brand item) and f (weekend) are true**:
   - e = product_brands = "Third-party brands only"? Yes
   - f = order_day = "Saturday"? Yes
   - **Result**: False (e is false) → Skip to next condition.

4. **Apply default "No promotion"**:
   - All conditions false → Default promotion is "No promotion".

## Cautions
- Ensure facts are evaluated in order (a/b → c/d → e/f).
- Verify that each fact is used exactly once across conditions.
- Environment feedback always overrides the skill's output.
- "CNY 20 off" only applies when both d and e are true.
- "Double points" takes precedence over "CNY 20 off" if both conditions are met.
- "Free shipping" is applied only if no higher-priority promotions are valid.