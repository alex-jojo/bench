# Promotion Selector by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) and applying the first true condition's associated promotion. If all conditions are false, default to "No promotion".

## Possible Strategies
1. Check if the order is a first-time order (a). If true, apply "Double points".
2. If a is false, check if the subtotal meets the threshold (d). If true, apply "CNY 20 off".
3. If d is false, check if the order was placed on a weekend (f). If true, apply "Free shipping".
4. If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **od-od05-h15**: Prioritize conditions a → d → f strictly. Use the condition-priority-evaluator to determine the first true condition.
- **od-od05-h07**: Store-brand items (e) do not override condition priority. Combinations require additional facts (c, e) but are not applicable here.
- **od-od05-h16**: Default to "No promotion" only when all conditions (a, d, f) are false.

## Execution Checklist
- **Verify first-time order (a)**: `prior_completed_orders == 0` → True.
- **Check subtotal threshold (d)**: `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200` → False (86 < 200).
- **Confirm weekend purchase (f)**: `order_day` is "Wednesday" → False.
- **Apply promotion for first-time order (a)**: "Double points" is selected as the first true condition.

## Cautions
- Ensure conditions are evaluated in exact priority order (a → d → f).
- Store-brand items (e) do not override condition priority.
- Default to "No promotion" only when all conditions are false.
- The order was placed through the app (c), but this does not affect the promotion selection in this scenario.

Current observations and environment feedback always override this skill.