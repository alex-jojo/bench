# Evaluate Promotion Eligibility

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label for an order based on six binary facts (a-f) and three ordered conditions, with a default fallback

## Possible Strategies
1. Check conditions in strict order: 
   - Condition 1: (b AND c) → "CNY 20 off" (member + app order)
   - Condition 2: (a AND d) → "CNY 20 off" (first order + subtotal ≥ CNY 200)
   - Condition 3: (e AND f) → "Free shipping" (store-brand + weekend)
2. Apply first matching condition, default to "No promotion" if none match

## Retrieved Lessons
- check-merchandise-subtotal-for-cny20-off: Verify subtotal threshold for promotions
- OD-od11-h16: Consider membership, weekend placement, and subtotal in condition evaluation
- OD-od11-h15: Account for store-brand item dependencies in promotion logic

## Execution Checklist
1. Confirm order metadata:
   - a: prior_completed_orders = 2 → false
   - b: membership_status = "Member" → true
   - c: order_channel = "Website" → false
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 → true
   - e: product_brands = "Includes a store-brand item" → true
   - f: order_day = "Saturday" → true

2. Evaluate conditions in order:
   - Condition 1: (b AND c) → (true AND false) = false
   - Condition 2: (a AND d) → (false AND true) = false
   - Condition 3: (e AND f) → (true AND true) = true

3. Apply first true condition:
   - Condition 3 matches → "Free shipping"

## Cautions
- Order channel (website vs app) may disqualify certain promotions
- Prior order count affects first-order condition validity
- Store-brand item presence may trigger specific promotion rules
- Must follow strict condition evaluation order from task definition

Current observations and environment feedback always override this skill.