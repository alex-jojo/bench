# Promotion Selection by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in priority order (a → d → f).

## Possible Strategies
1. Check if the order is a first order (a)
2. Check if subtotal meets threshold (d)
3. Check if order was placed on weekend (f)
4. Apply corresponding promotion based on first true condition

## Retrieved Lessons
- When a is true, apply "Double points" promotion
- When d is true, apply "CNY 20 off" promotion
- When f is true, apply "Free shipping" promotion
- If all conditions are false, default to "No promotion"

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a)
- Check if `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d)
- Check if `order_day` is Saturday/Sunday (f)
- If any condition is true, apply corresponding promotion
- If all conditions are false, select "No promotion"

## Cautions
- Conditions must be evaluated in strict priority order (a → d → f)
- Ensure correct mapping of conditions to promotions
- Verify all facts are mutually exclusive across conditions

Current observations and environment feedback always override this skill.