# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
1. Check if the order was placed via the app (c) and has a subtotal ≥200 (d). If true, apply "CNY 20 off".
2. If the first condition fails, check if the order includes a store-brand item (e) and was placed on Saturday (f). If true, apply "Free shipping".
3. If the second condition fails, check if it's the customer's first order (a). If true, apply "Double points".
4. If all conditions fail, apply "No promotion".

## Retrieved Lessons
- **CNY 20 off**: Triggered by app (c) and subtotal ≥200 (d) [OD-od07-h08].
- **Free shipping**: Triggered by store-brand item (e) and Saturday (f) [OD-od07-h13].
- **Double points**: Triggered by first order (a) [OD-od07-h03].

## Execution Checklist
1. Check if order_channel is "App" (c) and merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d). If true, select "CNY 20 off".
2. Else, check if product_brands includes "store-brand item" (e) and order_day is "Saturday" (f). If true, select "Free shipping".
3. Else, check if prior_completed_orders is 0 (a). If true, select "Double points".
4. Else, select "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Do not skip or re-evaluate conditions.
- Ensure all six facts (a-f) are used exactly once across the three conditions.
- Environment feedback always overrides this skill.