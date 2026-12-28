# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on order attributes and condition evaluation.

## Possible Strategies
Evaluate the three conditions in order. The first true condition determines the promotion. If none are true, apply "No promotion".

## Retrieved Lessons
- **OD-od02-h05**: If the merchandise subtotal is at least CNY 200, apply "CNY 20 off".
- **OD-od02-h02**: If the order is placed on Saturday, apply "Free shipping".
- **OD-od02-h11**: If the order includes a store-brand item, apply "Double points".

## Execution Checklist
1. **Check Condition d (subtotal ≥ CNY 200)**: The order has a subtotal of 218 CNY, which satisfies this condition.
2. **Check Condition f (order placed on Saturday)**: The order was placed on Saturday, which also satisfies this condition.
3. **Check Condition e (store-brand item)**: The order includes third-party brands, so this condition is false.
4. **Check Condition a (first order)**: The customer has prior orders, so this condition is false.
5. **Check Condition b (membership)**: The customer is a regular customer, so this condition is false.
6. **Check Condition c (app usage)**: The order was placed via the website, so this condition is false.

## Cautions
- Ensure conditions are evaluated in the correct order. If "d" is evaluated first, "CNY 20 off" applies. If "f" is evaluated first, "Free shipping" applies.
- The three conditions must collectively use all six facts (a-f) exactly once. Verify that the conditions are structured to prioritize the correct evaluation order.
- If the order day is Saturday, "Free shipping" may apply even if other conditions are true. Confirm the condition order to resolve ambiguity.