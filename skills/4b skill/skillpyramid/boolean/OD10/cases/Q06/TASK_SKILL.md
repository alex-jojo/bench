# Promotion Selector for Sequential Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion for an order based on specific conditions related to the customer's order details.

## Possible Strategies
Evaluate the three conditions in order. If any condition is met, apply the corresponding promotion. If none are met, default to "No promotion".

## Retrieved Lessons
- The correct promotion is determined by checking three conditions in sequence, with the first true condition taking precedence.
- Conditions may involve combinations of facts such as (a ∧ e), (b ∧ d), or (d ∧ e ∧ f).
- The default is "No promotion" if none of the conditions are met.

## Execution Checklist
1. Check if the customer is a first order (a = true).
   - If true, apply "Double points".
   - If false, proceed to the next condition.
2. Check if the customer is a member (b = true) and the subtotal is ≥ CNY 200 (d = true).
   - If true, apply "CNY 20 off".
   - If false, proceed to the next condition.
3. Check if the subtotal is ≥ CNY 200 (d = true), the order includes a store-brand item (e = true), and the order was placed on Saturday or Sunday (f = true).
   - If true, apply "Free shipping".
   - If false, default to "No promotion".

## Cautions
- Ensure that each condition is evaluated in the specified order.
- Verify that all facts are correctly applied to the conditions.
- If the customer's order details do not meet any of the conditions, the default promotion "No promotion" is applied.