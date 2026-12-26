# Promotion Eligibility Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on order facts (a-f) and apply the first matching promotion rule in order, defaulting to "No promotion" if none apply.

## Possible Strategies
1. Parse order facts into structured variables (a-f)
2. Evaluate conditions in defined order using available facts
3. Select first-matching promotion rule
4. Apply default if no conditions match

## Retrieved Lessons
- check-merchandise-subtotal-for-cny20-off: Verifies CNY 200 threshold for discounts
- OD-od11-h16: Evaluates member status, app orders, and weekend placements
- OD-od11-h06: Determines when CNY 20 off is inapplicable despite other conditions

## Execution Checklist
1. Confirm order facts:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (false, "Regular customer")
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false, 86)
   - e = product_brands includes store-brand (true)
   - f = order_day is Saturday/Sunday (true)

2. Evaluate conditions in order:
   - Condition 1: (a AND b) → Double points (false, b is false)
   - Condition 2: (c AND d) → CNY 20 off (false, d is false)
   - Condition 3: (e AND f) → Free shipping (true, both e and f are true)

3. Apply first-matching promotion:
   - "Free shipping" matches condition 3

4. If no conditions match, apply default "No promotion"

## Cautions
- Must respect strict condition evaluation order
- Requires accurate mapping of facts to condition parameters
- Default case must be explicitly handled when all conditions fail

Current observations and environment feedback always override this skill.