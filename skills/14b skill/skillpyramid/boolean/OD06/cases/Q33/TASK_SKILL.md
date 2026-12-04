# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on ordered condition checks and fact evaluation.

## Possible Strategies
Evaluate three prioritized logical conditions using the six facts (a-f) as defined in the task structure. Apply the first matching condition or default to "No promotion" if all fail.

## Retrieved Lessons
- **OD-od06-h12**: Free shipping requires (d AND e) - not applicable here (e is false)
- **OD-od06-h16**: Free shipping requires (e AND f) - not applicable here (e and f are false)
- **free-shipping-for-app-store-brand**: Free shipping requires (c AND e) - not applicable here (c and e are false)
- **od-od06-h05**: Free shipping requires (b AND f) - not applicable here (b and f are false)
- **OD-od06-h07**: Free shipping requires (c AND d) - not applicable here (c is false)

## Execution Checklist
1. Parse order attributes into boolean flags for facts a-f:
   - a: false (prior_completed_orders = 2)
   - b: false (membership_status = "Regular customer")
   - c: false (order_channel = "Website")
   - d: true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200)
   - e: false (product_brands = "Third-party brands only")
   - f: false (order_day = "Wednesday")

2. Evaluate three ordered conditions in sequence:
   - Condition 1: (d AND e) → "Free shipping" (fails, e is false)
   - Condition 2: (b AND d AND e) → "CNY 20 off" (fails, b and e are false)
   - Condition 3: (a AND d AND e) → "Double points" (fails, a and e are false)

3. Apply default promotion label "No promotion" when all conditions fail

## Cautions
- Ensure condition evaluation order matches task specification
- Verify all six facts are uniquely allocated across conditions
- Default promotion applies only when all conditions fail
- No promotion conditions are met in this case due to e = false and c = false

Current observations and environment feedback always override this skill.