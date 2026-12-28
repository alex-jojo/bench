# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order conditions, prioritizing first-order status and store-brand items on weekends.

## Possible Strategies
1. Check if the order is a first-order (a). If true, apply "Double points".
2. If not, check if the customer is a member (b), the order includes a store-brand item (e), and the order was placed on Saturday (f). If all true, apply "Double points".
3. If not, check if the subtotal is at least CNY 200 (d), the order includes a store-brand item (e), and the order was placed on Saturday (f). If all true, apply "CNY 20 off".
4. If none of the above, default to "No promotion".

## Retrieved Lessons
- If the customer is a Member (b) and the order includes a store-brand item (e), apply "Double points" (OD-od01-h08).
- If the order is placed on Saturday (f), includes a store-brand item (e), and subtotal is at least CNY 200 (d), apply "CNY 20 off" (OD-od01-h18).
- First-order status (a) takes precedence over other conditions (OD-od01-h07).

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a is true). If yes, select "Double points".
- Else, check if `membership_status` is "Member" (b), `product_brands` includes "store-brand" (e), and `order_day` is "Saturday" (f). If all true, select "Double points".
- Else, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d), `product_brands` includes "store-brand" (e), and `order_day` is "Saturday" (f). If all true, select "CNY 20 off".
- Else, select "No promotion".

## Cautions
- Conditions must be evaluated in strict order. First-order status (a) always takes precedence.
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across the three conditions.
- Environment feedback always overrides this skill.