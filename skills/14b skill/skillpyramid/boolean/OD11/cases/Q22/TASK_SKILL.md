# Promotion Eligibility Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on six facts (a-f) and three ordered conditions, selecting the first applicable promotion or defaulting to "No promotion"

## Possible Strategies
1. Parse order data into the six defined facts (a-f)
2. Evaluate conditions in strict priority order (Condition 1 → Condition 2 → Condition 3)
3. Apply the first matching promotion or default if all conditions fail

## Retrieved Lessons
- "check-merchandise-subtotal-for-cny20-off" provides validation for the CNY 200 subtotal threshold required for "CNY 20 off"
- "OD-od11-h15" establishes that store-brand item presence (e) must be explicitly checked before other conditions
- "OD-od11-h06" confirms that non-app orders (¬c) block "CNY 20 off" even with other conditions met

## Execution Checklist
1. Confirm order facts:
   - a = false (prior_completed_orders = 2)
   - b = false (membership_status = "Regular customer")
   - c = true (order_channel = "App")
   - d = false (merchandise_subtotal = 86 < 200)
   - e = true (product_brands = "Includes a store-brand item")
   - f = true (order_day = "Saturday")

2. Evaluate conditions in order:
   - Condition 1: (a AND b) → "Double points" (false)
   - Condition 2: (c AND d) → "CNY 20 off" (false)
   - Condition 3: (e AND f) → "Free shipping" (true)

3. Apply first true condition: "Free shipping"

## Cautions
- Conditions must be evaluated in strict priority order
- Each fact (a-f) must be used exactly once across conditions
- Default "No promotion" only applies if all three conditions fail
- The "CNY 20 off" condition requires both app placement (c) and CNY 200+ subtotal (d)

Current observations and environment feedback always override this skill.