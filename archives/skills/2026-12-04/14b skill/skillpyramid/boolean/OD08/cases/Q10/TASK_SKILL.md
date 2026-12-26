# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) to select the correct promotion from four options. If all conditions are false, apply the default promotion.

## Possible Strategies
1. Map order facts to a-f variables
2. Evaluate conditions in sequence using shared logic
3. Select first matching promotion
4. Apply default if no conditions match

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when merchandise subtotal ≥ CNY 200 and includes store-brand item (facts d AND e)
- **od-od08-h06**: Free shipping for store-brand weekend orders (facts e AND f)
- **evaluate-conditions-and-apply-promotion**: Core logic for ordered condition evaluation with strict fact usage constraints

## Execution Checklist
1. Map order details to facts:
   - a = false (prior_completed_orders = 2)
   - b = true (membership_status = "Member")
   - c = false (order_channel = "Website")
   - d = false (subtotal = 86 < 200)
   - e = true (product_brands = "Includes a store-brand item")
   - f = true (order_day = "Saturday")

2. Evaluate conditions in order:
   - Condition 1: e AND f → "Free shipping" (from od-od08-h06)
   - Condition 2: (b AND d) → "Double points" (if applicable)
   - Condition 3: (c OR f) → "CNY 20 off" (if applicable)

3. Apply the first true condition. If all false, use default "No promotion".

## Cautions
- Ensure each fact is used exactly once across conditions
- Conditions must be evaluated in strict sequence
- Default applies only when all three conditions are false
- Current observation overrides any inferred logic

Current observations and environment feedback always override this skill.