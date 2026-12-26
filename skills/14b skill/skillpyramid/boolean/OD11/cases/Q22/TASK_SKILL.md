# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using the six facts (a-f), applying the first true condition. If none match, use the default promotion.

## Possible Strategies
1. Parse order facts into a-f variables
2. Evaluate conditions in predefined order: 
   - Condition 1: e (store-brand item)
   - Condition 2: c AND d (app + subtotal ≥200)
   - Condition 3: e AND f (store-brand item + weekend)
3. Select first matching promotion
4. Apply default if no conditions match

## Retrieved Lessons
- OD-od11-h09: Free shipping requires app order (c) + subtotal ≥200 (d)
- OD-od11-h05: CNY 20 off applies when store-brand item (e) is first condition
- promotion-condition-evaluation: Evaluate facts in fixed order to determine promotion

## Execution Checklist
1. Map order facts to a-f:
   - a: false (prior_completed_orders = 2)
   - b: false (membership_status = "Regular customer")
   - c: true (order_channel = "App")
   - d: false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e: true (product_brands = "Includes a store-brand item")
   - f: true (order_day = "Saturday")
2. Evaluate conditions in order:
   - Condition 1: e (true) → Apply "CNY 20 off"
   - If Condition 1 false, check Condition 2: c AND d (false)
   - If Condition 2 false, check Condition 3: e AND f (true but not evaluated)
3. Select first matching promotion label from allowed_values_for_label

## Cautions
- Condition evaluation order is critical and must be strictly followed
- Default promotion applies only when all three conditions are false
- Facts a-f must be mapped correctly to conditions
- Membership status (b) is false in this case, which affects other potential conditions

Current observations and environment feedback always override this skill.