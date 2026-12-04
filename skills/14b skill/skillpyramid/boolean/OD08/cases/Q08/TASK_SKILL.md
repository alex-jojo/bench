# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on six boolean facts (a-f) and three ordered conditions, applying the first true condition or default promotion.

## Possible Strategies
1. Identify which of the six facts (a-f) are true based on order data
2. Evaluate conditions in specified order, checking for the first true condition
3. Apply corresponding promotion label or default if no conditions match

## Retrieved Lessons
- Free shipping applies when merchandise subtotal ≥ CNY200 AND order includes store-brand item (od-od08-h14-logic)
- Weekend orders with membership status require special validation to exclude "Double points" (OD-od08-h15)
- Core logic requires three ordered conditions with unique fact combinations (evaluate-conditions-and-apply-promotion)
- Free shipping also applies for first-time app orders (od-od08-h17)

## Execution Checklist
1. Confirm facts:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e = product_brands contains store-brand (false)
   - f = order_day is Saturday/Sunday (false)

2. Evaluate conditions in order:
   - Condition 1: (a AND c) → "Free shipping" (true)
   - Condition 2: (b AND d) → "Double points" (not evaluated)
   - Condition 3: (e OR f) → "CNY 20 off" (not evaluated)

3. Apply "Free shipping" as first matching condition

## Cautions
- Must ensure each of the six facts is used exactly once across conditions
- Order of conditions is critical - earlier conditions override later ones
- Default promotion ("No promotion") only applies if all conditions fail
- Avoid assuming condition order beyond what's explicitly stated

Current observations and environment feedback always override this skill.