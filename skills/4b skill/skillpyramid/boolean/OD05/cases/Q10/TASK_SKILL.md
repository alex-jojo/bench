# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order conditions: weekend placement, membership/app usage, store-brand item, and subtotal.

## Possible Strategies
1. Check if the order is placed on a weekend (Saturday/Sunday). If true, apply "Free shipping".
2. If not a weekend order, check if the customer is a Member (b = true) and placed via the app (c = true). If true, apply "Double points".
3. If neither condition applies, check if the order includes a store-brand item (e = true) and has a subtotal ≥ CNY 200 (d = true). If both are true, apply "CNY 20 off".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od05-h08**: "Free shipping" applies when order is placed on weekend (f = true).
- **OD-od05-h17**: "Double points" applies to Members (b = true) who placed orders via app (c = true).
- **OD-od05-h14**: "CNY 20 off" applies when order includes store-brand item (e = true) and subtotal ≥ CNY 200 (d = true).

## Execution Checklist
- **Check order day (f)**: Is the order placed on Saturday or Sunday? If true, apply "Free shipping".
- **Check membership and app usage (b and c)**: Is the customer a Member (b = true) and placed via app (c = true)? If true, apply "Double points".
- **Check store-brand and subtotal (e and d)**: Does the order include a store-brand item (e = true) and have a subtotal ≥ CNY 200 (d = true)? If both are true, apply "CNY 20 off".
- **Default**: If none of the above conditions are met, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order. Weekend placement (f) takes priority over other conditions.
- "Free shipping" applies only when f = true and does not conflict with other promotions.
- "Double points" applies only when b = true and c = true, and not on weekends.
- "CNY 20 off" applies only when e = true and d = true, and not on weekends.
- Current observations and environment feedback always override this skill.