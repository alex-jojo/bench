# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three sequentially ordered conditions to determine the applicable promotion for a customer order, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Parse order metadata into boolean facts (a-f)
2. Evaluate conditions in strict sequence:
   - Condition 1: a (first order) AND b (Member status)
   - Condition 2: c (app channel) AND d (subtotal ≥ CNY 200)
   - Condition 3: e (store-brand item) AND f (weekend order)
3. Apply the first matching promotion or default if all conditions fail

## Retrieved Lessons
- From "promotion-evaluation-logic": Conditions must be evaluated in strict sequence with no overlap in fact usage
- From "OD-od12-h04": First-order (a) and subtotal ≥ CNY 200 (d) combination triggers "CNY 20 off"
- From "OD-od12-h15": App channel (c) and subtotal ≥ CNY 200 (d) combination triggers "Free shipping"
- From "OD-od12-h12": Three conditions must be checked in order with specific fact combinations

## Execution Checklist
1. Verify order metadata:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (false)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands includes store-brand (true)
   - f = order_day is Saturday/Sunday (false)

2. Evaluate conditions in sequence:
   - Condition 1: a AND b → (true AND false) = false
   - Condition 2: c AND d → (true AND false) = false
   - Condition 3: e AND f → (true AND false) = false

3. Apply default "No promotion" when all conditions fail

## Cautions
- Each of the six facts (a-f) must be used exactly once across conditions
- Order of evaluation is critical - later conditions should never override earlier ones
- Default "No promotion" should only be applied when all three conditions explicitly fail
- Membership status (b) is false for "Regular customer" and must be explicitly "Member" to trigger condition 1

Current observations and environment feedback always override this skill.