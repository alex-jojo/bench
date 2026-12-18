# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on the evaluation of ordered conditions and a default fallback.

## Possible Strategies
1. Evaluate conditions in priority order: subtotal ≥200 (d), weekend order (f), first order (a).
2. Apply the first true condition's promotion.
3. Use "No promotion" as default if all conditions are false.

## Retrieved Lessons
- **od-od09-h14**: Prioritize subtotal ≥200 (d) as the primary condition for "CNY 20 off".
- **od-od09-h13**: Weekend orders (f) are secondary conditions.
- **od-od09-h08**: First order (a) is a tertiary condition.

## Execution Checklist
1. **Check subtotal ≥200 (d)**: The order subtotal is 218 CNY, which meets the threshold.
2. **Check weekend order (f)**: The order was placed on Saturday, which is a weekend.
3. **Check first order (a)**: The customer has zero prior completed orders.
4. **Apply promotion**: Since condition **d** is true and evaluated first, apply "CNY 20 off".

## Cautions
- Ensure conditions are evaluated in the exact priority order: d > f > a.
- "No promotion" is only used if all conditions are false.
- Verify that the subtotal is calculated before discounts and excludes shipping.