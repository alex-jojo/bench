# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the promotion for an order based on first-order status, app usage, subtotal, and weekend placement.

## Possible Strategies
1. Check if the order is a first order (a = true). If true, apply "Double points".
2. If not a first order, check if the order was placed via the app (c = true) and subtotal ≥ CNY 200 (d = true). If both are true, apply "CNY 20 off".
3. If neither of the above, check if the order was placed on Saturday or Sunday (f = true). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h11**: First-order status overrides other conditions.
- **OD-od01-h17**: Subtotal ≥ CNY 200 triggers "CNY 20 off".
- **OD-od01-h15**: Weekend orders (Saturday/Sunday) trigger "Free shipping".

## Execution Checklist
- **Check a (first order)**: If true, apply "Double points".
- **Else check c AND d (app and subtotal ≥ 200)**: If true, apply "CNY 20 off".
- **Else check f (Saturday/Sunday)**: If true, apply "Free shipping".
- **Else apply "No promotion"**.

## Cautions
- Conditions must be evaluated in the specified order.
- Each fact is used exactly once across the three conditions.
- Ensure the order context includes all relevant facts (a, c, d, f).
- The default promotion ("No promotion") is applied only when all conditions are false.

Current observations and environment feedback always override this skill.