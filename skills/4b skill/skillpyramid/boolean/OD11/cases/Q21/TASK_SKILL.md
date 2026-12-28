# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion for an order based on membership status, app usage, subtotal, and order day.

## Possible Strategies
1. Check if the order was placed via app (c = true) and has a subtotal ≥ CNY 200 (d = true). If so, apply "Double points".
2. If the first condition fails, check if the order was placed on Saturday/Sunday (f = true). If so, apply "Free shipping".
3. If the first two conditions fail, check if the order includes a store-brand item (e = true) and has a subtotal ≥ CNY 200 (d = true). If so, apply "CNY 20 off".
4. If none of the conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od11-h09**: Double points for first orders via app with subtotal ≥ CNY 200 (but this case is not applicable as the customer has 2 prior orders).
- **cny-20-off-store-brand**: CNY 20 off for store-brand items with sufficient subtotal (not applicable here as the product brands are third-party).
- **OD-od11-h16**: Promotion logic delegation based on app usage, subtotal, and order day (applies here).

## Execution Checklist
- **Check app usage (c)**: True (order placed via app).
- **Check subtotal (d)**: True (218 CNY ≥ 200).
- **Check order day (f)**: True (Saturday).
- **Check store-brand item (e)**: False (third-party brands only).

## Cautions
- "Double points" takes precedence over "CNY 20 off" if both conditions are met.
- "Free shipping" is applied only if no higher-priority promotions are valid.
- "No promotion" is the default when none of the conditions are met.
- Always verify the order day and app usage first, as they are critical factors.

Current observations and environment feedback always override this skill.