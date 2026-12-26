# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using facts a-f to determine the applicable promotion label.

## Possible Strategies
1. Parse order details into six binary facts (a-f)
2. Evaluate three conditions in sequence using AND/OR logic
3. Apply the first true condition's mapped promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From OD-od05-h08: When order_channel is "App" (c) AND order_day is weekend (f), apply "CNY 20 off"
- From OD-od05-h17: When membership is "Member" (b) AND subtotal ≥ 200 (d), apply "Double points"
- From OD-od05-h05: When subtotal ≥ 200 (d) AND weekend order (f), apply "Free shipping"

## Execution Checklist
1. Parse order details into facts:
   - a = prior_completed_orders == 0? (False)
   - b = membership_status == "Member"? (False)
   - c = order_channel == "App"? (True)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200? (True)
   - e = product_brands contains store-brand? (False)
   - f = order_day is Saturday/Sunday? (True)

2. Evaluate conditions in order:
   - Condition 1: (b AND d) → False (b is false)
   - Condition 2: (c AND f) → True (App + Saturday)
   - Condition 3: (d OR e) → True (d is true)

3. Apply first true condition:
   - Condition 2 (c AND f) maps to "CNY 20 off"

## Cautions
- Must ensure each of the six facts is used exactly once across conditions
- Must respect the ordered evaluation sequence of conditions
- Must verify condition-to-label mappings through empirical validation
- If conditions are ordered differently, results may vary

Current observations and environment feedback always override this skill.