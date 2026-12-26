# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate three sequentially ordered conditions using available order facts, selecting the first matching promotion. If all conditions fail, apply the default promotion.

## Retrieved Lessons
- promotion-assignment-sequential-evaluation: Provides framework for ordered condition evaluation
- OD-od09-h03: Demonstrates handling of membership status and store-brand item checks
- OD-od09-h14: Shows evaluation of merchandise subtotal and prior orders
- OD-od09-h11: Illustrates handling of numeric subtotal thresholds

## Execution Checklist
1. Parse order facts into structured variables:
   - a = (prior_completed_orders == 0) → false
   - b = (membership_status == "Member") → false
   - c = (order_channel == "App") → false
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → true
   - e = (product_brands == "Includes a store-brand item") → true
   - f = (order_day in ["Saturday", "Sunday"]) → false

2. Evaluate conditions in sequence:
   - Condition 1: a AND d → false (a is false)
   - Condition 2: b AND e → false (b is false)
   - Condition 3: c OR f → false (both are false)

3. Apply default "No promotion" since all conditions are false

## Cautions
- Conditions must be evaluated in strict sequence
- Default promotion only applies when all conditions explicitly fail
- Must use exact fact values (e.g., "Regular customer" explicitly negates membership status)

Current observations and environment feedback always override this skill.