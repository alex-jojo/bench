# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on the order's characteristics by evaluating specific conditions in sequence.

## Possible Strategies
Evaluate the order's facts in the order of conditions a, b, c, d, e, f. The first true condition determines the promotion. If none are true, apply the default "No promotion".

## Retrieved Lessons
- Check if the customer is a first order (a) or member (b) for potential promotions.
- Verify if the order was placed via the app (c) and if the subtotal meets thresholds (d).
- Confirm if the order includes a store-brand item (e) and was placed on weekends (f).

## Execution Checklist
1. Check if the customer is a first order (a): false (prior_completed_orders=2).
2. Check if the customer is a member (b): false (membership_status="Regular customer").
3. Check if the order was placed via the app (c): true (order_channel="App").
4. Check if the subtotal meets CNY 200 (d): false (merchandise_subtotal_cny_before_discounts_excluding_shipping=86).
5. Check if the order includes a store-brand item (e): false (product_brands="Third-party brands only").
6. Check if the order was placed on Saturday or Sunday (f): false (order_day="Wednesday").

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure all facts are considered exactly once across the three conditions.
- If none of the conditions are met, the default "No promotion" applies.
Current observations and environment feedback always override this skill.