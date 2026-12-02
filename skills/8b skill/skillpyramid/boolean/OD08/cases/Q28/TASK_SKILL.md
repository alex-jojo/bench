# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order attributes by evaluating conditions in sequence and applying the first true condition.

## Possible Strategies
1. Check if the customer's first order (a) is true.
2. Evaluate membership status (b) and weekend order (f) combination.
3. Confirm app purchase (c) or subtotal threshold (d).

## Retrieved Lessons
- **OD-od08-h09**: If `a` (first order) is true, the promotion is "Double points".
- **OD-od08-h20**: Membership (b) and weekend (f) combination influences promotion selection.
- **OD-od08-h16**: Default to "No promotion" if all conditions fail.

## Execution Checklist
- **Check first order (a)**: True (prior_completed_orders = 0).
- **Check membership (b)**: False (status is "Regular customer").
- **Check app purchase (c)**: True (order_channel = "App").
- **Check subtotal (d)**: True (218 ≥ 200).
- **Check store-brand (e)**: True (product_brands includes store-brand item).
- **Check weekend (f)**: True (order_day = "Saturday").

Evaluate conditions in order:
1. **Condition 1**: If `a` is true → "Double points".
2. **Condition 2**: If `b` and `f` are true → "CNY 20 off".
3. **Condition 3**: If `c` or `d` is true → "Free shipping".

If all conditions fail, default to "No promotion".

## Cautions
- Ensure conditions are evaluated in exact order.
- Membership status must be "Member" for `b` to apply.
- Feedback rules out "Free shipping" and "Double points" if conditions are not met.
Current observations and environment feedback always override this skill.