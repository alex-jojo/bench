# Promotion Determination Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on predefined conditions, prioritizing the first true condition in the sequence: first-order status, store-brand item + Saturday placement, and subtotal threshold. Default to "No promotion" if none apply.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If not, check if the order includes a store-brand item (e) and was placed on Saturday (f). If true, apply "CNY 20 off".
3. If not, check if the merchandise subtotal meets the CNY 200 threshold (d). If true, apply "Free shipping".
4. If none of the above conditions are met, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h11**: First-order status (a) takes precedence. If true, "Double points" is applied regardless of other factors.
- **OD-od01-h02**: Store-brand item (e) and Saturday (f) combination triggers "CNY 20 off" if first-order conditions fail.
- **OD-od01-h17**: Subtotal threshold (d) triggers "Free shipping" if previous conditions are false.

## Execution Checklist
- **Check a (first order)**: True (prior_completed_orders = 0) → Apply "Double points".
- **Check e (store-brand item) and f (Saturday)**: Both true, but a is already true → Skip.
- **Check d (subtotal ≥ 200)**: 86 CNY < 200 → Skip.
- **Default**: "No promotion" is not selected because a is true.

## Cautions
- Conditions must be evaluated in strict order. First-order status (a) always takes precedence.
- Ensure all six facts (a, b, c, d, e, f) are uniquely assigned across conditions.
- The membership status (b) is irrelevant here since a is true.
- The order channel (c) is relevant for first-order checks but does not override a.