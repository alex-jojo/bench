# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order attributes, evaluating conditions in priority order: first-order status, store-brand item, and order day. Apply the first valid condition's promotion; otherwise, default to "No promotion".

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the order includes a store-brand item (e). If true, apply "CNY 20 off".
3. If not, check if the order was placed on Saturday/Sunday (f). If true, apply "Free shipping".
4. If none apply, default to "No promotion".

## Retrieved Lessons
- **OD-od01-h11**: First-order status (a) takes precedence. If true, "Double points" applies.
- **OD-od01-h02**: Store-brand item (e) with Saturday (f) triggers "CNY 20 off".
- **OD-od01-h17**: Subtotal ≥ CNY 200 (d) triggers "CNY 20 off" if not overridden by other conditions.
- **OD-od01-h18**: Order day (f) and store-brand item (e) are evaluated after first-order status.

## Execution Checklist
- **Check a (first order)**: Prior completed orders = 2 → false.
- **Check e (store-brand item)**: "Includes a store-brand item" → true.
- **Check f (Saturday/Sunday)**: Order day = Wednesday → false.
- **Apply "CNY 20 off"** as the first true condition.

## Cautions
- Strictly follow condition evaluation order: a → e → f.
- Ensure all six facts (a, b, c, d, e, f) are uniquely assigned to the three conditions.
- Environment feedback always overrides this skill.