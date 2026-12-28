# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. Check if the customer is a member (b) and placed via the app (c). If true, apply "Double points".
3. Check if the subtotal is ≥ CNY 200 (d), includes a store-brand item (e), and was placed on Saturday/Sunday (f). If true, apply "CNY 20 off".
4. If none of the above, apply "No promotion".

## Retrieved Lessons
- First-order status (a) triggers "Double points" when true.
- Membership (b) and app order (c) together trigger "Double points".
- App order (c) with subtotal ≥ 200 (d) triggers "CNY 20 off".

## Execution Checklist
1. Check if `prior_completed_orders = 0` (a is true). If yes, apply "Double points".
2. Check if `membership_status = "Member"` (b is true) and `order_channel = "App"` (c is true). If yes, apply "Double points".
3. Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200` (d is true), `product_brands = "Includes a store-brand item"` (e is true), and `order_day = "Saturday"` or `"Sunday"` (f is true). If yes, apply "CNY 20 off".
4. If all conditions false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict sequence. Earlier conditions override later ones.
- "Regular customer" status makes membership (b) false.
- Store-brand item (e) is a separate condition that only applies if the subtotal and day conditions are met.
Current observations and environment feedback always override this skill.