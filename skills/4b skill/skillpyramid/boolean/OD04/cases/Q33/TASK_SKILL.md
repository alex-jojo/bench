# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on the order's attributes and condition evaluation.

## Possible Strategies
1. Check if the customer's first order status (a) is true. If true, apply "Double points".
2. If a is false, check if the order includes a store-brand item (e) and was placed on a weekend (f). If both are true, apply "Free shipping".
3. If neither a nor e/f apply, check if the order was placed via the app (c) and includes a store-brand item (e). If both are true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **FIRST-ORDER-PROMOTION**: Apply "Double points" if the customer's first order (a) is true.
- **OD-od04-h11**: Apply "Free shipping" if the order includes a store-brand item (e) and was placed on a weekend (f).
- **OD-od04-h20**: Apply "Free shipping" if the order was placed via the app (c) and includes a store-brand item (e).

## Execution Checklist
- **Check a (first order)**: The customer has 2 prior orders → false.
- **Check b (membership)**: Membership is "Regular customer" → false.
- **Check c (app usage)**: Order placed via Website → false.
- **Check d (subtotal ≥200)**: Subtotal is 218 CNY → true.
- **Check e (store-brand item)**: Product brands are "Third-party brands only" → false.
- **Check f (weekend)**: Order day is Wednesday → false.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b → c → d → e → f).
- Verify that all six facts are used once across the conditions.
- If the subtotal meets the threshold (d), but no other conditions apply, default to "No promotion".
- The promotion "CNY 20 off" is not explicitly covered in the conditions, so it is only applied if none of the other conditions are met.