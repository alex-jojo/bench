# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by sequentially evaluating logical expressions composed of six binary facts (a-f), with the first true condition dictating the promotion outcome and a default fallback if all conditions fail.

## Possible Strategies
Evaluate conditions in predefined order, checking for logical expressions of 1-3 facts. Apply the corresponding promotion label when a condition is true, stopping after the first true condition. Use the default "No promotion" if all conditions fail.

## Retrieved Lessons
- promotion-evaluation-logic: Evaluates promotions using ordered conditions composed of six binary facts with a default fallback
- OD-od03-h07: When a and c are true but b, d, e, f are false, default "No promotion" applies
- OD-od03-h16: If a, c, e, and f are true, at least one condition must apply
- OD-od03-h02: If b (Member) and f (weekend) are true, apply "Free shipping"
- OD-od03-h11: If order day is Saturday/Sunday (f), apply "Free shipping"
- OD-od03-h04: If c (app) and d (subtotal ≥ CNY 200), apply "Free shipping"

## Execution Checklist
1. Check if condition 1 (likely c AND d) is true:
   - order_channel is "App" (c = true)
   - merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ CNY 200 (d = true)
   - If true, apply "Free shipping"

2. If condition 1 is false, check condition 2 (likely b AND f):
   - membership_status is "Member" (b = true)
   - order_day is Saturday/Sunday (f = false)
   - If true, apply "Free shipping"

3. If condition 2 is false, check condition 3 (likely a OR e):
   - prior_completed_orders = 0 (a = false)
   - product_brands includes store-brand items (e = false)
   - If true, apply "Double points" or "CNY 20 off"

4. If all conditions are false, apply default "No promotion"

## Cautions
- Ensure each of the six facts is used exactly once across conditions
- Conditions must be evaluated in order; earlier conditions override later ones
- Default applies only if all conditions are false
- Current observation shows order_day is Wednesday (f = false) and product_brands are third-party only (e = false)

Current observations and environment feedback always override this skill.