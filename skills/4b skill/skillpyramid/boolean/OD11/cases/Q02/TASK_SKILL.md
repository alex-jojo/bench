# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order conditions evaluated in strict priority order.

## Possible Strategies
1. Check if the order meets the highest-priority condition (first order + app + subtotal ≥ CNY 200) → "Double points"
2. If not, check if the order includes a store-brand item and subtotal ≥ CNY 200 → "CNY 20 off"
3. If not, check if the order was placed on weekend → "Free shipping"
4. Default to "No promotion" if none of the conditions are met

## Retrieved Lessons
- **cny-20-off-store-brand**: Applies "CNY 20 off" when subtotal ≥ CNY 200 and store-brand item is present
- **OD-od11-h09**: Prioritizes "Double points" for first orders via app with sufficient subtotal, then "CNY 20 off" for store-brand items

## Execution Checklist
1. **Check first order status (a)**: Is this the customer's first order? (prior_completed_orders = 0)
   - In this case: **false** (prior_completed_orders = 2)
2. **Check app usage (c)**: Was the order placed through the app? (order_channel = "App")
   - In this case: **true**
3. **Check subtotal threshold (d)**: Is the subtotal ≥ CNY 200? (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)
   - In this case: **false** (subtotal = 86)
4. **Check store-brand item (e)**: Does the order include a store-brand item? (product_brands = "Includes a store-brand item")
   - In this case: **true**
5. **Check weekend placement (f)**: Was the order placed on Saturday/Sunday? (order_day = "Wednesday")
   - In this case: **false**

## Cautions
- Conditions must be evaluated in strict order of priority: first order + app + subtotal > store-brand + subtotal > weekend
- Subtotal thresholds are critical for "CNY 20 off" and "Double points" promotions
- Membership status (b) and prior orders (a) are only relevant for specific promotions
- Environment feedback always overrides this skill

Current observations and environment feedback always override this skill.