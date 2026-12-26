# Promotion Evaluation Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the six order facts (a-f) and the ordered condition evaluation logic.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), ensuring each fact is used exactly once across conditions. Apply the first true condition; if none, use the default "No promotion".

## Retrieved Lessons
- **od-od02-h10**: Use fact a (first order) and d (subtotal ≥ CNY 200) to apply "CNY 20 off".
- **od-od02-h17**: Use fact e (store-brand item) to apply "Free shipping".
- **od-od02-h02**: Use facts b (Member) and c (app order) to apply "Free shipping".

## Execution Checklist
1. Parse order data to identify which of the six facts (a-f) are true:
   - a: False (prior_completed_orders = 2)
   - b: False (membership_status = "Regular customer")
   - c: False (order_channel = "Website")
   - d: False (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e: False (product_brands = "Third-party brands only")
   - f: True (order_day = "Saturday")
2. Evaluate the three conditions in order:
   - **Condition 1**: a AND d → False (a = False, d = False)
   - **Condition 2**: e → False (e = False)
   - **Condition 3**: b AND c → False (b = False, c = False)
3. If all conditions are false, apply the default "No promotion".

## Cautions
- Ensure all six facts are used exactly once across the three conditions.
- The order of condition evaluation is critical (first true condition determines the promotion).
- The default "No promotion" applies only if all conditions are false.
- Fact f (order_day) is true but not used in any of the three conditions, as no retrieved skill explicitly incorporates it into a condition.

Current observations and environment feedback always override this skill.