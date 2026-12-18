# Promotion Condition Priority Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating conditions in priority order (a → d → f) using the condition-priority-evaluator framework. The first true condition dictates the promotion. If all are false, apply the default.

## Possible Strategies
1. Check if the order is a first-time order (a)
2. Verify if the subtotal meets the threshold (d)
3. Confirm if the order was placed on a weekend (f)
4. Use the first true condition to determine the promotion

## Retrieved Lessons
- Use condition-priority-evaluator for a, d, f sequence
- Prioritize store-brand items in first-time orders (e) but follow a → d → f order
- Apply shared condition evaluation logic for consistent results

## Execution Checklist
- Check if `prior_completed_orders` is 0 (a)
- Verify `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200 (d)
- Confirm `order_day` is Saturday/Sunday (f)
- If a is true → Apply "Double points"
- If d is true → Apply "CNY 20 off"
- If f is true → Apply "Free shipping"
- If all false → Apply "No promotion"

## Cautions
- Conditions are evaluated strictly in sequence: a → d → f
- Store-brand items (e) and membership status (b) are not part of the priority sequence but may influence other promotions
- Default applies when all conditions fail or combinations are unmet

Current observations and environment feedback always override this skill.