# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order characteristics to determine the applicable promotion based on prioritized conditions.

## Possible Strategies
1. Check if the first order (a), app (c), and subtotal ≥ CNY 200 (d) are all true. If so, apply "CNY 20 off".
2. If not, check if the order was placed via the app (c) and includes a store-brand item (e). If so, apply "Double points".
3. If not, check if the customer is a member (b) and the order includes a store-brand item (e). If so, apply "CNY 20 off".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- OD-od09-h06: Double points apply when app (c) and store-brand item (e) are true, with priority given to first order, app, and subtotal conditions.
- OD-od09-h19: CNY 20 off applies when subtotal (d) is ≥ 200, unless higher-priority conditions (like first order, app, or store-brand item) are met first.
- OD-od09-h13: CNY 20 off applies when membership (b) and store-brand item (e) are true, after checking higher-priority conditions.

## Execution Checklist
- Check if a (first order) is true: Yes (prior_completed_orders = 0)
- Check if c (app) is true: Yes (order_channel = "App")
- Check if d (subtotal ≥ 200) is true: Yes (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
- Since a, c, and d are all true, apply "CNY 20 off" promotion.

## Cautions
- Ensure condition evaluation order strictly follows the problem's specified priority (a, c, d first).
- Avoid conflicting promotions when multiple conditions are met.
- Current observations and environment feedback always override this skill.