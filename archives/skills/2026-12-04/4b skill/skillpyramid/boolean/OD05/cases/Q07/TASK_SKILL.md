# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion based on the customer's order details by evaluating specific conditions in sequence.

## Possible Strategies
Evaluate the conditions in the order of a (first order), d (subtotal ≥ CNY 200), and e (store-brand item). If none are met, use the default promotion.

## Retrieved Lessons
- Check condition a (first order) first. If true, apply "Double points".
- If a is false, check condition d (subtotal ≥ CNY 200). If true, apply "CNY 20 off".
- If d is false, check condition e (store-brand item). If true, apply "Free shipping".
- If none of the above conditions are met, apply "No promotion".

## Execution Checklist
1. Check if the order is a first order (a is true). If yes, apply "Double points".
2. If a is false, check if the subtotal is ≥ CNY 200 (d is true). If yes, apply "CNY 20 off".
3. If d is false, check if the order includes a store-brand item (e is true). If yes, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Cautions
- Ensure the conditions are evaluated in the specified order (a → d → e).
- Verify that the order details correctly reflect the facts (a, d, e).
- If the order details do not meet any of the conditions, the default promotion ("No promotion") should be applied.