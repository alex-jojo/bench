# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts from the order to determine the applicable promotion, prioritizing the first true condition.

## Possible Strategies
1. Parse order facts into boolean variables a-f
2. Evaluate conditions in sequence using fact combinations
3. Map first true condition to promotion label
4. Apply default if no conditions are met

## Retrieved Lessons
- From OD-od12-h04: When a (first order) and d (subtotal ≥ 200) are true, "CNY 20 off" applies. This is supported by trajectory H04 where `prior_completed_orders = 0` (a = true) and `merchandise_subtotal_cny_before_discounts_excluding_shipping = 218` (d = true).
- From promotion-evaluation-logic: Conditions must be evaluated in strict order, with each condition using unique fact combinations from a-f.

## Execution Checklist
1. Verify order facts:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (false)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday/Sunday (false)

2. Evaluate conditions in order:
   - Condition 1: a AND d → true → "CNY 20 off"
   - Condition 2: b AND c → false (b is false)
   - Condition 3: e → true (but only evaluated if previous conditions are false)

3. Apply first true condition: "CNY 20 off" from Condition 1

## Cautions
- Ensure conditions are evaluated in strict sequence
- Verify each fact's boolean status before condition evaluation
- Default "No promotion" only applies if all three conditions are false
- Each fact (a-f) must be used exactly once across the three conditions

Current observations and environment feedback always override this skill.