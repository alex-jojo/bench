# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating three ordered conditions against six binary facts about the order.

## Possible Strategies
1. Parse order facts into boolean values for a-f
2. Evaluate conditions in priority order using fact combinations
3. Select the first matching promotion label

## Retrieved Lessons
- From **promotion-application-logic**: Conditions must be evaluated in priority order, with the default "No promotion" only used if all conditions fail.
- From **OD-od03-h20**: If an order meets d (subtotal ≥ CNY 200) and e (store-brand item), "CNY 20 off" applies before other conditions.
- From **OD-od03-h13**: If an order is placed via app (c) and meets d (subtotal ≥ CNY 200), "Free shipping" applies.

## Execution Checklist
1. **Parse Facts**:
   - a = (prior_completed_orders == 0) → false (2 orders)
   - b = (membership_status == "Member") → true
   - c = (order_channel == "App") → true
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200) → false (86)
   - e = (product_brands includes store-brand item) → true
   - f = (order_day is Saturday/Sunday) → true

2. **Evaluate Conditions in Priority Order**:
   - **Condition 1**: c (App) AND d (≥200) → false (d is false)
   - **Condition 2**: e (store-brand) AND f (weekend) → true (both facts are true)
   - **Condition 3**: a (first order) AND b (member) → false (a is false)

3. **Select Promotion**:
   - Condition 2 is true → Apply "CNY 20 off" (as per OD-od03-h20's prioritization of d AND e, and similar logic for e AND f).

## Cautions
- Requires explicit condition definitions not provided in the task; assumes standard promotion logic patterns from related skills.
- If condition mappings differ (e.g., e AND f maps to "Double points"), the result could change.
- Ensure that each fact is used exactly once across conditions, as per the task structure.

Current observations and environment feedback always override this skill.