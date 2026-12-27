# Promotion Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion for an order based on sequential conditions involving six distinct facts.

## Possible Strategies
Evaluate three sequential conditions using the six facts (a, b, c, d, e, f). Apply the first true condition; default to "No promotion" if none are met. Conditions are checked in the order: (a AND b) → (c AND f) → (d AND e).

## Retrieved Lessons
- Sequential condition evaluator (OD-od10-h10): Ensures conditions are evaluated in strict order with all six facts used exactly once.
- Condition-based promotion hierarchy (OD-od10-h03): Maps true conditions to specific promotions ("Double points", "Free shipping", "CNY 20 off").

## Execution Checklist
1. Check if (a AND b) is true:
   - a = first order (prior_completed_orders = 0 → true)
   - b = member (membership_status = "Member" → true)
   - Condition 1: true → apply "Double points"
2. If condition 1 is false, check if (c AND f) is true:
   - c = order via app (order_channel = "App" → true)
   - f = order on weekend (order_day = "Wednesday" → false)
   - Condition 2: false
3. If condition 2 is false, check if (d AND e) is true:
   - d = subtotal ≥ CNY 200 (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 → true)
   - e = store-brand item (product_brands = "Third-party brands only" → false)
   - Condition 3: false
4. All conditions false → apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order (1 → 2 → 3)
- Ensure all six facts (a, b, c, d, e, f) are used exactly once across conditions
- Environment feedback always overrides this skill
- "Double points" applies only when (a AND b) is true
- "Free shipping" applies only when (c AND f) is true
- "CNY 20 off" applies only when (d AND e) is true