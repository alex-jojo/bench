# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion applied by the store based on order conditions.

## Possible Strategies
Evaluate the three conditions in order: a (first order), d (subtotal ≥ CNY 200), and f (Saturday/Sunday). Apply the first true condition. If none are true, use the default "No promotion".

## Retrieved Lessons
- **OD-od05-h05**: If d (subtotal ≥ 200) and f (Saturday) are both true, "Free shipping" applies. However, this conflicts with the framework's stated order of conditions.
- **OD-od05-h03**: If d is true, "CNY 20 off" applies.
- **OD-od05-h04**: If f is true, "Free shipping" applies.

## Execution Checklist
1. **Check condition a (first order)**: 
   - Fact: `prior_completed_orders` is 2 → **false**.
2. **Check condition d (subtotal ≥ CNY 200)**: 
   - Fact: `merchandise_subtotal_cny_before_discounts_excluding_shipping` is 218 → **true**.
   - Apply "CNY 20 off".
3. **Check condition f (Saturday/Sunday)**: 
   - Fact: `order_day` is "Saturday" → **true**, but condition d is already true, so this step is skipped.

## Cautions
- Ensure conditions are evaluated in the specified order (a → d → f).
- Verify that all facts are applied correctly. If d is true, it takes precedence over f.
- If the order meets both d and f, "CNY 20 off" applies due to the condition order.