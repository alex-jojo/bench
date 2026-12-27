# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the order's attributes and condition evaluation order.

## Possible Strategies
1. Check if the customer is a first-time orderer (a = true). If true, apply "Double points".
2. If a is false, check if the order was placed via the app (c = true). If true, apply "Free shipping".
3. If c is false, check if the order was placed on Saturday (f = true). If true, apply "CNY 20 off".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h18**: "Double points" applies to first-time orders (a = true).
- **OD-od04-h03**: "Free shipping" applies to app orders (c = true).
- **OD-od04-h20**: "CNY 20 off" applies to Saturday orders (f = true).

## Execution Checklist
1. **Check first-order status (a)**:
   - If `prior_completed_orders = 0`, apply "Double points".
   - Else, proceed to next condition.
2. **Check app usage (c)**:
   - If `order_channel = "App"`, apply "Free shipping".
   - Else, proceed to next condition.
3. **Check weekend placement (f)**:
   - If `order_day = "Saturday"`, apply "CNY 20 off".
   - Else, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order: a → c → f.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Verify that "Double points" takes precedence over other promotions when a = true.
- Confirm that "Free shipping" and "CNY 20 off" are only applied when a = false.
- The default "No promotion" applies only when none of the conditions are met.