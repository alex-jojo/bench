# Promotion Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) using the condition-priority-evaluator.

## Possible Strategies
1. Check if the order is a first-time order (condition a)
2. Verify if the subtotal meets the threshold (condition d)
3. Confirm if the order was placed on a weekend (condition f)
4. Apply the default promotion if all conditions are false

## Retrieved Lessons
- Use the condition-priority-evaluator for strict a → d → f order
- Map subtotal threshold (d) to "CNY 20 off" promotion
- Weekend purchase (f) only applies if prior conditions are false

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a = true)
- Verify `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d = true)
- Confirm `order_day` is Saturday/Sunday (f = true)
- If all conditions are false, default to "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order
- Membership status and store-brand items are irrelevant for this logic
- Weekend purchase (f) only applies if prior conditions are false

Current observations and environment feedback always override this skill.