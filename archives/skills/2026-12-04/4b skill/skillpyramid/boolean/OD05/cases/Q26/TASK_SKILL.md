# Promotion Determination Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from ["Double points", "CNY 20 off", "Free shipping", "No promotion"] based on order attributes.

## Possible Strategies
Evaluate the order against three conditions in order: (a) first order, (d) subtotal ≥ CNY 200, (f) placed on Saturday/Sunday. Apply the first true condition. If none apply, use "No promotion".

## Retrieved Lessons
- **OD-od05-h03**: Subtotal ≥ 200 (d) triggers "CNY 20 off".
- **OD-od05-h14**: Subtotal ≥ 200 (d) and store-brand item (e) confirm "CNY 20 off".
- **OD-od05-h04**: Saturday (f) triggers "Free shipping", but only if d is false.

## Execution Checklist
1. **Check condition a (first order)**: Customer has 2 prior orders → false.
2. **Check condition d (subtotal ≥ CNY 200)**: Subtotal is 218 → true. Apply "CNY 20 off".
3. **Check condition f (Saturday/Sunday)**: Order day is Wednesday → false.
4. **Default**: "No promotion" (not needed here).

## Cautions
- Conditions are evaluated in strict order. Conflicting facts (e.g., store-brand item) do not override condition priority.
- Membership status (b) and app placement (c) are not part of the three conditions but may influence other promotions if conditions d/f are false.
- Always prioritize the first true condition in the sequence: a → d → f.