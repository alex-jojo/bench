# Evaluate Checkout Promotion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (from "Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the six order facts (a-f) and condition evaluation order

## Possible Strategies
Evaluate three ordered conditions using the six defined variables (a-f) to select the first matching promotion, defaulting to "No promotion" if none apply. Use retrieved subtotal validation patterns and condition evaluation logic from related skills.

## Retrieved Lessons
- check-merchandise-subtotal-for-cny20-off: subtotal threshold verification pattern (d ≥ CNY 200)
- OD-od11-h16: weekend + subtotal + membership evaluation logic
- OD-od11-h10: first-time order evaluation for website channel

## Execution Checklist
1. Parse order facts:
   - a = false (prior_completed_orders = 2)
   - b = false (membership_status = "Regular customer")
   - c = false (order_channel = "Website")
   - d = true (merchandise_subtotal = 218 ≥ CNY 200)
   - e = false (product_brands = "Third-party brands only")
   - f = true (order_day = "Saturday")

2. Evaluate conditions in priority order:
   - Condition 1: (a ∧ b ∧ c) → "Double points" (not applicable, a = false)
   - Condition 2: (b ∧ c ∧ [d ≥ CNY 200]) → "CNY 20 off" (not applicable, b = false, c = false)
   - Condition 3: (e ∧ f) → "Free shipping" (not applicable, e = false)

3. Apply default "No promotion" when all conditions fail

## Cautions
- Must strictly follow condition evaluation order
- Avoid assuming fact relationships not explicitly defined
- Handle default case when all conditions fail
- Website channel (c = false) prevents promotion eligibility for conditions requiring app orders
- Store-brand items (e) are required for "Free shipping" condition

Current observations and environment feedback always override this skill.