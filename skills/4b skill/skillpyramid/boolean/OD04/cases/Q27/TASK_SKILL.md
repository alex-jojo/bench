# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate an order against three prioritized conditions to determine the applicable promotion. If no condition is met, apply the default "No promotion".

## Possible Strategies
1. Check if the customer is a first-time orderer (a = true) → "Double points".
2. If not, check if the order was placed via app (c = true) and includes a store-brand item (e = true) → "CNY 20 off".
3. If not, check if the merchandise subtotal is ≥ CNY 200 (d = true) and the order was placed on a weekend (f = true) → "Free shipping".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od04-h01**: First-order status (a) takes precedence over other conditions.
- **OD-od04-h02**: "CNY 20 off" applies when subtotal ≥ 200 and no store-brand item.
- **OD-od04-h17**: "Free shipping" applies when subtotal ≥ 200 and weekend placement.

## Execution Checklist
- **Check first-order status (a)**: If `prior_completed_orders = 0`, apply "Double points".
- **Check app usage (c) and store-brand item (e)**: If both are true, apply "CNY 20 off".
- **Check subtotal (d) and weekend placement (f)**: If both are true, apply "Free shipping".
- **Default**: If none of the above, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order; higher-priority conditions override lower ones.
- Ensure the order's facts (a, b, c, d, e, f) are correctly mapped to the conditions.
- Environment feedback always overrides the generated skill.