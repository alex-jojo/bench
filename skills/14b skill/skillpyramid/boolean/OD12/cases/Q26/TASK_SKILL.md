# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which promotion applies based on the customer's order metadata using a structured condition evaluation process.

## Possible Strategies
Evaluate three ordered conditions sequentially using the six defined facts (a-f), applying the first matching promotion and defaulting to "No promotion" if all conditions fail.

## Retrieved Lessons
- promotion-evaluation-logic: Sequential evaluation of conditions with default fallback
- OD-od12-h12: Ordered conditions for "Double points", "CNY 20 off", and "Free shipping"
- OD-od12-h04: Handling of numerical thresholds and membership status

## Execution Checklist
1. Parse order metadata to determine truth values of facts a-f:
   - a: False (prior_completed_orders = 2)
   - b: False (membership_status = "Regular customer")
   - c: True (order_channel = "App")
   - d: True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e: True (product_brands = "Includes a store-brand item")
   - f: False (order_day = "Wednesday")

2. Evaluate conditions in strict sequence:
   - Condition 1: a AND b → "Double points" (both false)
   - Condition 2: c AND d → "CNY 20 off" (both true)
   - Condition 3: e AND f → "Free shipping" (e true, f false)

3. Apply the first true condition (Condition 2) and stop evaluation.

## Cautions
- Ensure each of the six facts is used exactly once across conditions
- Order of condition evaluation determines outcome
- Default promotion applies only when all conditions are false

Current observations and environment feedback always override this skill.