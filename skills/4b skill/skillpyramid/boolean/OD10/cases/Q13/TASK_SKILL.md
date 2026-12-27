# Promotion Chooser (OD-od10)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions based on six factual conditions in sequence, applying the first true condition or defaulting to "No promotion" if none are met.

## Possible Strategies
1. Check if the customer is a first-order buyer (a = true)
2. Check if the customer is a member (b = true)
3. Check if the order was placed via the app (c = true)
4. Check if the subtotal meets the threshold (d = true)
5. Check if the order includes a store-brand item (e = true)
6. Check if the order was placed on Saturday/Sunday (f = true)

## Retrieved Lessons
- **OD-od10-h10**: Sequential condition evaluation with all six facts used exactly once
- **OD-od10-h16**: "CNY 20 off" applies when subtotal ≥ 200 (fact d)
- **OD-od10-h08**: Default "No promotion" when all three conditions (a/c, b/d, e/f) are false

## Execution Checklist
1. **Check a**: Is this a first order? (prior_completed_orders = 2 → false)
2. **Check b**: Is the customer a member? (membership_status = "Regular customer" → false)
3. **Check c**: Was the order placed via the app? (order_channel = "Website" → false)
4. **Check d**: Is the subtotal ≥ 200? (merchandise_subtotal_cny = 86 → false)
5. **Check e**: Does the order include a store-brand item? (product_brands = "Third-party brands only" → false)
6. **Check f**: Was the order placed on Saturday/Sunday? (order_day = "Wednesday" → false)

All conditions are false → Apply default promotion: **"No promotion"**

## Cautions
- Ensure conditions are evaluated in strict order (a → b → c → d → e → f)
- Verify that all six facts are accounted for across conditions
- Current observations override any pre-defined logic
- If conditions are restructured (e.g., using OR instead of AND), outcomes may change