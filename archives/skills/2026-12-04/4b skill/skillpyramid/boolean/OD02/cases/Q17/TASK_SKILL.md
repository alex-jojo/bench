# Condition-Based Promotion Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the first true condition's promotion when evaluating order criteria in sequence, using the provided facts.

## Possible Strategies
1. Evaluate the three conditions in order: a (first order), b (member), c (app), then check the default (d, e, f).
2. Use the first true condition to select the promotion. If none are true, apply the default.

## Retrieved Lessons
- **OD-od02-h11**: Applies "Double points" when an order includes a store-brand item (e) and was placed on a weekend (f).
- **OD-od02-h10**: Applies "CNY 20 off" when the subtotal meets condition d (≥ CNY 200).
- **OD-od02-h12**: Applies "Free shipping" when the order is placed via the app (c) and includes a store-brand item (e).

## Execution Checklist
1. **Check condition a**: Is this the customer's first order? (prior_completed_orders = 0)
   - If true, apply "Double points" (from OD-od02-h11).
2. **Check condition b**: Is the customer a member? (membership_status = "Member")
   - If true, apply "Double points" (from OD-od02-h11).
3. **Check condition c**: Was the order placed through the app? (order_channel = "App")
   - If true, apply "Free shipping" (from OD-od02-h12).
4. **Check condition d**: Is the subtotal ≥ CNY 200? (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200)
   - If true, apply "CNY 20 off" (from OD-od02-h10).
5. **Check condition e**: Does the order include a store-brand item? (product_brands = "Includes a store-brand item")
   - If true, apply "Double points" (from OD-od02-h11).
6. **Check condition f**: Was the order placed on Saturday or Sunday? (order_day = "Saturday" or "Sunday")
   - If true, apply "Double points" (from OD-od02-h11).
7. **Default**: If none of the above conditions are true, apply "No promotion".

## Cautions
- Conditions must be evaluated in the specified order (a → b → c → d → e → f).
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions and the default.
- Verify that the promotion aligns with the first true condition's rule.
- If multiple conditions are true, the first one in the sequence takes precedence.