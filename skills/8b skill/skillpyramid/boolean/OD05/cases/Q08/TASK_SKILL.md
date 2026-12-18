# Promotion Selector by Condition Priority

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (first order > subtotal threshold > weekend purchase) and applying the corresponding promotion. Default to "No promotion" if no conditions are met.

## Possible Strategies
1. Check if the order is the customer's first order (a)
2. If not, verify if the subtotal meets the threshold (d)
3. If neither, confirm if the order was placed on a weekend (f)
4. Apply the promotion associated with the first true condition
5. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- Use the condition-priority-evaluator to strictly enforce a → d → f evaluation order
- First orders (a) trigger "Double points" promotion
- Subtotal ≥ CNY 200 (d) triggers "CNY 20 off" promotion
- Weekend purchases (f) trigger "Free shipping" promotion
- Always default to "No promotion" when all conditions fail

## Execution Checklist
- Check if `prior_completed_orders == 0` (first order)
- If true, apply "Double points" promotion
- If false, check if `merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200`
- If true, apply "CNY 20 off" promotion
- If false, check if `order_day` is Saturday/Sunday
- If true, apply "Free shipping" promotion
- If all checks fail, apply "No promotion"

## Cautions
- Strictly follow the a → d → f priority order
- Ensure no condition overlaps or conflicts
- Verify all numerical thresholds match exact values
- The default applies only when all conditions are explicitly false

Current observations and environment feedback always override this skill.