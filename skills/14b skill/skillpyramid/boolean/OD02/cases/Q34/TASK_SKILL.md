# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on six binary facts and three ordered conditions, defaulting to "No promotion" if no conditions are met.

## Possible Strategies
1. Parse order data into six binary facts (a-f)
2. Evaluate conditions in predefined sequence
3. Apply first matching promotion or default

## Retrieved Lessons
- From **ordered-condition-promotion-evaluation**: Conditions must be evaluated in exact order, using each fact exactly once across conditions.
- From **OD-od02-h07**: "CNY 20 off" applies when a (first order) AND d (subtotal ≥ 200) are true.
- From **OD-od02-h09**: "Double points" applies when c (app) AND d (subtotal ≥ 200) are true.
- From **OD-od02-h14**: "Double points" may apply when d (subtotal ≥ 200) AND e (store-brand item) are true.
- From **OD-od02-h05**: "Free shipping" may apply when d (subtotal ≥ 200) is true alone.

## Execution Checklist
1. **Parse facts**:
   - a = prior_completed_orders == 0? (False: 2 orders)
   - b = membership_status == "Member"? (True)
   - c = order_channel == "App"? (False: Website)
   - d = merchandise_subtotal >= 200? (True: 218 CNY)
   - e = product_brands include store-brand? (False: Third-party only)
   - f = order_day is Saturday/Sunday? (False: Wednesday)

2. **Evaluate conditions**:
   - **Condition 1**: a AND d → False (a is false)
   - **Condition 2**: c AND d → False (c is false)
   - **Condition 3**: e AND f → False (both false)

3. **Apply default**: "No promotion" when all conditions fail.

## Cautions
- Conditions must be evaluated in exact sequence; order determines outcome.
- Each fact (a-f) is used exactly once across conditions.
- "No promotion" is only applied when all three conditions are explicitly false.
- Avoid assuming condition structures not confirmed by evidence.

Current observations and environment feedback always override this skill.