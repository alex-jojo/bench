# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion applied by the store based on order attributes and conditions.

## Possible Strategies
1. Check if the order is a first order (a) and placed via app (c). If true, apply "Double points" if the customer is a member (b). 
2. Check if the order includes a store-brand item (e) and has a subtotal ≥200 (d). If true, apply "CNY 20 off".
3. Check if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **Double points**: Apply if the customer is a member (b), first order (a), and placed via app (c).
- **CNY 20 off**: Apply if the order includes a store-brand item (e) and subtotal ≥200 (d).
- **Free shipping**: Apply if the order was placed on a weekend (f).

## Execution Checklist
- Check if `prior_completed_orders` is 0 (first order) and `order_channel` is "App".
- Check if `product_brands` includes "store-brand item" and `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200.
- Check if `order_day` is "Saturday" or "Sunday".
- If none of the above conditions are met, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order. 
- Ensure each fact (a-f) is used exactly once across conditions.
- Current observations and environment feedback always override this skill.