# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the correct promotion based on the order's conditions, prioritizing the first valid condition.

## Possible Strategies
1. Check if the customer is a first-time orderer (a). If true, apply "Double points".
2. If a is false, check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
3. If e is false, check if the order was placed on Saturday or Sunday (f). If true, apply "Free shipping".
4. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h03**: Use the first-order check for "Double points" and prioritize store-brand item (e) for "CNY 20 off".
- **OD-od04-h17**: Ensure conditions are evaluated in order (a → e → f) and apply the first true condition.
- **OD-od04-h02**: Apply "CNY 20 off" when the order includes a store-brand item (e) and meets other criteria.

## Execution Checklist
- **Check first-order status (a)**: If `a = true`, apply "Double points".
- **Check store-brand item (e)**: If `e = true`, apply "CNY 20 off".
- **Check weekend placement (f)**: If `f = true`, apply "Free shipping".
- **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in the correct order (a → e → f).
- Verify that all six facts (a-f) are used exactly once across the three conditions.
- The "CNY 20 off" promotion applies only when the store-brand item (e) is present, not based on subtotal (d).
- The "Free shipping" promotion applies only when the order is placed on a weekend (f), not based on app usage (c).