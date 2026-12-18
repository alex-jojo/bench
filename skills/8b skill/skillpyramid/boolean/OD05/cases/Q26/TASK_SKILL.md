# Promotion Condition Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) and applying the corresponding promotion label.

## Possible Strategies
1. Check if the order is a first-time order (a). If true, apply "Double points".
2. If a is false, check if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If d is false, check if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **od-od05-h15**: Prioritize conditions in strict order (a → d → f) and use the first true condition to select the promotion.
- **od-od05-h18**: Apply "CNY 20 off" when d is the first true condition, regardless of other factors.
- **od-od05-h07**: Additional checks for app orders (c) or store-brand items (e) may modify outcomes but are secondary to condition priority.

## Execution Checklist
- **Check first-time order (a)**: `prior_completed_orders == 0` → false.
- **Check subtotal threshold (d)**: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → true (218).
- **Check weekend purchase (f)**: `order_day in ["Saturday", "Sunday"]` → false (Wednesday).
- **Apply promotion for d**: "CNY 20 off" (since d is the first true condition).

## Cautions
- Ensure conditions are evaluated in exact order (a → d → f).
- Verify that store-brand items (e) or app orders (c) do not override condition priority unless explicitly stated.
- Default to "No promotion" only when all conditions are false.

Current observations and environment feedback always override this skill.