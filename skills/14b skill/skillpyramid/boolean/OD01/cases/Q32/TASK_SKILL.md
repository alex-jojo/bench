# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to determine the correct promotion label from four options.

## Possible Strategies
1. Map order attributes to the six defined facts (a-f)
2. Evaluate conditions in strict sequence using fact combinations
3. Apply the first true condition's corresponding promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From OD-od01-h06: When all six facts are false, the default "No promotion" applies
- From evaluate-ordered-promotion-conditions: Conditions must be evaluated in strict order with unique fact combinations
- From OD-od01-h13: "CNY 20 off" requires both app channel (c) and subtotal ≥200 (d)

## Execution Checklist
1. Parse order data into six binary facts:
   - a: prior_completed_orders == 0? (False, 2 orders)
   - b: membership_status == "Member"? (False, "Regular customer")
   - c: order_channel == "App"? (False, "Website")
   - d: merchandise_subtotal ≥ 200? (True, 218 CNY)
   - e: product_brands include store-brand? (False, "Third-party only")
   - f: order_day is Saturday/Sunday? (True, Saturday)

2. Evaluate conditions in order:
   - Condition 1: Check if (c AND d) → False (c is false)
   - Condition 2: Check if (d AND f) → True (both facts true)
   - If Condition 2 is true, apply "Free shipping" and stop

3. If all conditions fail:
   - Apply default "No promotion"

## Cautions
- Must ensure all six facts are used exactly once across conditions
- Conditions must be evaluated in strict order
- Default is only applied when all conditions are explicitly false
- Do not assume promotion rules not explicitly stated in task definition

Current observations and environment feedback always override this skill.