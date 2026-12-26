# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order conditions, evaluating facts in sequence.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the customer is a member (b) and placed the order through the app (c). If true, apply "Double points".
3. If not, check if the merchandise subtotal is at least CNY 200 (d) and includes a store-brand item (e). If true, apply "Free shipping".
4. If not, check if the order was placed on a weekend (f). If true, apply "CNY 20 off".
5. If none of the above, apply "No promotion".

## Retrieved Lessons
- OD-od01-h19: "Double points" for member + store-brand item.
- OD-od01-h02: "CNY 20 off" for store-brand + weekend.
- OD-od01-h05: "CNY 20 off" for subtotal threshold.

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a). If true, apply "Double points".
- Else, check if `membership_status` is "Member" (b) and `order_channel` is "App" (c). If true, apply "Double points".
- Else, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d) and `product_brands` includes "store-brand" (e). If true, apply "Free shipping".
- Else, check if `order_day` is "Saturday" or "Sunday" (f). If true, apply "CNY 20 off".
- Else, apply "No promotion".

## Cautions
- Conditions must be checked in order. Ensure all six facts are used once across conditions.
- Prioritize the first true condition in the sequence.
- Environment feedback always overrides the skill.