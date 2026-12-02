# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in sequence. The first true condition determines the promotion; otherwise, "No promotion" is applied.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If both true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If both true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Prioritizes store-brand item (e) as the first condition for "Double points".
- **OD-od08-h19**: Applies "Free shipping" only when both d and e are true, but this is overridden by "Double points" if e is met first.
- **OD-od08-h03**: Ensures "Free shipping" is applied only after checking "Double points" conditions.

## Execution Checklist
- **Check e (store-brand item)**: The order includes a store-brand item → **true**.
- **Apply "Double points"** immediately due to the first true condition.
- **No further checks** needed since the first condition is met.

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c).
- "Double points" takes precedence over "Free shipping" or "CNY 20 off" if any of the three conditions are met.
- The order day (Saturday) does not override the first true condition in the sequence.

Current observations and environment feedback always override this skill.