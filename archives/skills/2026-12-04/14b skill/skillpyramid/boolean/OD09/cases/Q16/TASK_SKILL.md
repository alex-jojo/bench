# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label by evaluating three ordered conditions using the standardized logic: first-order member status (a AND b), then store-brand subtotal (d AND e), then weekend app order (f AND c). If all fail, apply "No promotion".

## Possible Strategies
Evaluate conditions sequentially:
1. Check if a (first order) AND b (member) is true → "Double points"
2. If not, check if d (subtotal ≥200) AND e (store-brand) is true → "Free shipping"
3. If not, check if f (weekend) AND c (app) is true → "CNY 20 off"
4. Default to "No promotion" if all fail

## Retrieved Lessons
- od-od09-h02: First-order, app-placed, and subtotal ≥200 conditions map to "Double points"
- od-od09-h12: Member status with subtotal <200 and no store-brand items maps to "No promotion"
- od-od09-h13: Weekend + app placement maps to "CNY 20 off"

## Execution Checklist
1. Confirm a = false (prior_completed_orders = 2)
2. Confirm b = true (membership_status = "Member")
3. Confirm c = true (order_channel = "App")
4. Confirm d = true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
5. Confirm e = false (product_brands = "Third-party brands only")
6. Confirm f = false (order_day = "Wednesday")
7. Evaluate conditions in order:
   - a AND b → false (a is false)
   - d AND e → false (e is false)
   - f AND c → false (f is false)
8. Apply default "No promotion" when all conditions fail

## Cautions
- Ensure all six facts are used exactly once across conditions
- Verify condition evaluation order is strictly sequential
- Confirm default applies only when all three conditions are false

Current observations and environment feedback always override this skill.