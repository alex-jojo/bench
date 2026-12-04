# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (\"Double points\", \"CNY 20 off\", \"Free shipping\", or \"No promotion\") by evaluating three ordered conditions using six unique facts about the order.

## Possible Strategies
1. Map the order data to the six facts (a-f)
2. Evaluate the three conditions in sequence using the known fact assignments
3. Apply the first true condition's promotion
4. Default to \"No promotion\" if all conditions are false

## Retrieved Lessons
- **promotion-evaluation-logic**: Conditions must be evaluated in sequence with unique fact assignments, and the first true condition determines the promotion.
- **OD-od07-h07**: When all facts are false, the default promotion applies.
- **OD-od07-h18**: If the customer is a member (b) and the subtotal is ≥ CNY 200 (d), \"Free shipping\" is applied.

## Execution Checklist
1. Parse the order data into the six facts:
   - a = prior_completed_orders == 0 (false in this case)
   - b = membership_status == \"Member\" (true)
   - c = order_channel == \"App\" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e = product_brands == \"store-brand item\" (false)
   - f = order_day is Saturday or Sunday (false)

2. Evaluate the three conditions in order:
   - **Condition 1**: d AND f (subtotal ≥200 AND weekend) → d is true, f is false → condition false
   - **Condition 2**: a AND b (first order AND member) → a is false, b is true → condition false
   - **Condition 3**: c AND e (app AND store-brand item) → c is true, e is false → condition false

3. Since all conditions are false, apply the default promotion: \"No promotion\"

## Cautions
- Ensure each of the six facts is used exactly once across conditions.
- The order of condition evaluation is critical; the first true condition determines the promotion.
- Default to \"No promotion\" only when all conditions are false.
- Verify that the current order's facts match the condition structure used in the task.

Current observations and environment feedback always override this skill.