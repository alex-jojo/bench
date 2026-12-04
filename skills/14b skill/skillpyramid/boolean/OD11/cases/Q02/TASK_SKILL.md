# Promotion Eligibility Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on order facts (a-f) and apply the first matching condition from the ordered set of rules

## Possible Strategies
1. Map order facts to variables a-f
2. Evaluate conditions in strict priority order
3. Apply first true condition or default if all fail

## Retrieved Lessons
- Check app channel and store-brand item combinations (OD-od11-h16)
- Verify CNY 200 threshold for discounts (check-merchandise-subtotal-for-cny20-off)
- Understand when CNY 20 off is inapplicable (OD-od11-h06)

## Execution Checklist
1. Confirm order facts:
   - a = false (prior_completed_orders = 2)
   - b = false (membership_status = Regular customer)
   - c = true (order_channel = App)
   - d = false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e = true (product_brands = Includes a store-brand item)
   - f = false (order_day = Wednesday)

2. Evaluate conditions in order:
   - Condition 1: (b AND c AND d) → CNY 20 off (false)
   - Condition 2: (a AND e AND f) → Free shipping (false)
   - Condition 3: (c AND e) → Double points (true)

3. Apply first true condition: "Double points"

## Cautions
- Conditions must be evaluated in strict order
- Default promotion applies only when all conditions fail
- Membership status affects multiple conditions

Current observations and environment feedback always override this skill.