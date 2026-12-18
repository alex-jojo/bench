# Promotion Condition Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) and mapping the first true condition to its corresponding promotion option.

## Possible Strategies
1. Check if the order is a first-time order (a). If true, apply "Double points".
2. If a is false, verify if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If d is false, confirm if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If all conditions fail, default to "No promotion".

## Retrieved Lessons
- **od-od05-h15**: Prioritize conditions in strict a → d → f order using the condition-priority-evaluator.
- **od-od05-h07**: Combinations like app placement (c) or store-brand items (e) may modify outcomes but do not override priority order.
- **od-od05-h18**: "CNY 20 off" applies when d is true and prioritized over e or f.

## Execution Checklist
- **Check first-time order (a)**: `prior_completed_orders == 0` → "Double points".
- **Check subtotal threshold (d)**: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → "CNY 20 off".
- **Check weekend placement (f)**: `order_day == "Saturday"` or `order_day == "Sunday"` → "Free shipping".
- **Default**: If none of a, d, or f are true, select "No promotion".

## Cautions
- Condition priority is strictly a → d → f; do not override this order.
- Store-brand items (e) or app placement (c) may influence promotions but are secondary to priority conditions.
- Ensure accurate extraction of boolean facts (a, d, f) from the order data.

Current observations and environment feedback always override this skill.