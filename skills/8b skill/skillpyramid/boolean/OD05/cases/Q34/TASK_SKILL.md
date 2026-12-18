# Promotion Selection by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) using the condition-priority-evaluator.

## Possible Strategies
1. Check if the order is the customer's first order (a)
2. Verify if the subtotal meets the threshold (d)
3. Confirm if the order was placed on a weekend (f)
4. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- The condition-priority-evaluator skill evaluates conditions in strict order: a → d → f
- A subtotal ≥ CNY 200 (d) triggers "CNY 20 off" promotion
- Membership status (b) and app placement (c) are not factors in this evaluation
- Store-brand items (e) and order day (f) are secondary conditions

## Execution Checklist
- Check if `prior_completed_orders` equals 0 (first order) → a = true
- Verify `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 → d = true
- Confirm `order_day` is Saturday/Sunday → f = true
- If all conditions are false, default to "No promotion"
- When d is true, apply "CNY 20 off" promotion

## Cautions
- Conditions are evaluated in strict priority order: a → d → f
- This skill does not account for membership status (b) or app placement (c)
- Ensure accurate calculation of subtotal before discounts and shipping
- Verify the order day is correctly identified as weekend (Saturday/Sunday)

Current observations and environment feedback always override this skill.