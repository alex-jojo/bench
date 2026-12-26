# Promotion Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order conditions evaluated in strict priority.

## Possible Strategies
1. Check if the customer's first order status (a) is true. If so, apply "Double points".
2. If a is false, check if the order was placed via the app (c) and includes a store-brand item (e). If both are true, apply "Free shipping".
3. If neither a nor (c and e) apply, check if the subtotal meets the threshold (d) and the order was placed on a weekend (f). If both are true, apply "CNY 20 off".
4. If none of the above conditions are met, default to "No promotion".

## Retrieved Lessons
- **OD-od04-h07**: "Free shipping" applies when a store-brand item (e) and weekend placement (f) are true, but only after first-order checks fail.
- **OD-od04-h20**: "Free shipping" applies when app usage (c) and store-brand item (e) are true, and first-order status (a) is false.
- **OD-od04-h11**: "Free shipping" applies when store-brand item (e) and weekend placement (f) are true, with no higher-priority promotions.

## Execution Checklist
- **Check first-order status (a)**: The customer has 2 prior orders → a is false.
- **Check app usage (c) and store-brand item (e)**: Both are true → apply "Free shipping".
- **Check subtotal (d) and weekend (f)**: Not required since (c and e) is true.
- **Default to "No promotion"**: Only if all conditions fail.

## Cautions
- Conditions must be evaluated in strict order: a → (c and e) → (d and f).
- "Free shipping" applies only when (c and e) or (e and f) are true, but not both.
- "Double points" takes precedence over all other promotions if a is true.
- Environment feedback always overrides the skill's logic.