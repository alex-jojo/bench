# Promotion Evaluation for Order Checkout

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion label (from "Double points", "CNY 20 off", "Free shipping", or "No promotion") based on six order attributes using a standardized condition evaluation sequence.

## Possible Strategies
Evaluate conditions in strict priority order: 
1. a AND b → "Double points"
2. d AND e → "Free shipping"
3. f AND c → "CNY 20 off"
Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- od-od09-h02: First-order app users with ≥CNY200 subtotal trigger specific promotions
- od-od09-h12: Membership status and subtotal interact with brand item presence
- OD-od09-h01: Store-brand items and weekend orders influence promotion eligibility

## Execution Checklist
1. Parse order facts:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (false, "Regular customer" instead)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday or Sunday (false, "Wednesday" instead)

2. Evaluate conditions in priority order:
   - Check if a AND b (first order AND member status) → false
   - Check if d AND e (subtotal ≥200 AND store-brand item) → true
   - If true, select "Free shipping" as promotion
   - If false, check f AND c (weekend AND app order) → false
   - If all conditions false, default to "No promotion"

## Cautions
- Membership status must be explicitly "Member" (not "Regular customer")
- Store-brand item presence must be explicitly confirmed
- Weekend check requires exact day matching (Saturday/Sunday)
- Conditions must be evaluated in strict priority order

Current observations and environment feedback always override this skill.