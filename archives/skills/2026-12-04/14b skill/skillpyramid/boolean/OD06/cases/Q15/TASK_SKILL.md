# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order using a prioritized condition framework and the six defined facts (a-f)

## Possible Strategies
Evaluate three prioritized conditions in sequence using the shared framework:
1. Check for "Free shipping" based on store-brand item and subtotal
2. Check for "CNY 20 off" based on membership, subtotal, and store-brand item
3. Check for "Double points" based on first-order status, subtotal, and store-brand item
Apply the first matching condition or default to "No promotion"

## Retrieved Lessons
- OD-od06-h12: Free shipping applies when merchandise subtotal ≥ CNY 200 **and** order includes store-brand item
- od-od06-h16: Free shipping applies when order includes store-brand item **and** placed on weekend
- od-od06-h05: Free shipping applies when Member **and** order placed on weekend (priority over other conditions)

## Execution Checklist
1. Verify facts:
   - a: prior_completed_orders = 2 → false
   - b: membership_status = "Member" → true
   - c: order_channel = "Website" → false
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200 → true
   - e: product_brands = "Includes a store-brand item" → true
   - f: order_day = "Saturday" → true

2. Evaluate conditions in priority order:
   - Condition 1: (d AND e) → "Free shipping" (from OD-od06-h12)
   - Condition 2: (b AND d AND e) → "CNY 20 off" (from od-od06-h16)
   - Condition 3: (a AND d AND e) → "Double points" (from od-od06-h03)

3. Apply the first true condition or default to "No promotion"

## Cautions
- Ensure conditions are evaluated in the correct priority order (d AND e > b AND d AND e > a AND d AND e)
- Verify that each fact is used exactly once across conditions
- Do not assume condition order if not explicitly defined in the task structure
- Confirm that the applied promotion matches the first true condition in the hierarchy

Current observations and environment feedback always override this skill.