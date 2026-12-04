# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on six binary facts (a-f) and three ordered conditions, selecting the first applicable promotion or defaulting to "No promotion".

## Possible Strategies
1. Map order attributes to binary facts a-f
2. Evaluate three ordered conditions using fact combinations
3. Select first true condition or default

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when merchandise subtotal ≥ CNY 200 (d) AND order includes store-brand item (e)
- **od-od08-h06**: Free shipping applies when order includes store-brand item (e) AND placed on weekend (f)
- **OD-od08-h15**: Conditions must avoid triggering "Double points" for first-time members (a and b true) with weekend orders (f true)

## Execution Checklist
1. Map order details to binary facts:
   - a: false (prior_completed_orders = 2)
   - b: false (membership_status = "Regular customer")
   - c: true (order_channel = "App")
   - d: false (merchandise_subtotal_cny_before_discounts_excluding_shipping = 86)
   - e: true (product_brands = "Includes a store-brand item")
   - f: true (order_day = "Saturday")
2. Evaluate conditions in order:
   - Condition 1: e AND f → "Free shipping" (both true)
   - Condition 2: c AND d → "CNY 20 off" (d is false)
   - Condition 3: a AND b → "Double points" (both false)
3. If all conditions false, apply default: "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Default is only used when all conditions explicitly fail
- Membership status (b) affects condition eligibility
- All six facts must be used exactly once across conditions

Current observations and environment feedback always override this skill.