# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six boolean facts (a-f) to determine the applicable promotion, prioritizing the first true condition. If none apply, default to "No promotion".

## Possible Strategies
1. Parse the order data into boolean facts a-f
2. Evaluate conditions in strict sequence using fact combinations
3. Apply the first true condition's associated promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From OD-od12-h04: When a (first order) and d (subtotal ≥ 200) are both true, "CNY 20 off" applies. This condition is not met here as a is false.
- From OD-od12-h02: When b (member) and c (app) are both true, "CNY 20 off" applies. This condition is not met here as b and c are false.
- From promotion-evaluation-logic: Conditions must be evaluated in strict order with unique fact combinations across conditions.

## Execution Checklist
1. Check if condition 1 (likely a AND d) is true:
   - a: false (prior_completed_orders = 2)
   - d: true (subtotal = 218)
   - Condition 1: false (requires both a and d)

2. Check if condition 2 (likely b AND c) is true:
   - b: false (membership_status = "Regular customer")
   - c: false (order_channel = "Website")
   - Condition 2: false

3. Check if condition 3 (likely e OR f) is true:
   - e: false (product_brands = "Third-party brands only")
   - f: false (order_day = "Wednesday")
   - Condition 3: false

4. Apply default promotion "No promotion" since all conditions are false

## Cautions
- Requires explicit condition definitions to map facts to promotions
- Assumes conditions are pre-defined in order
- Current observation overrides any assumptions about condition structure

Current observations and environment feedback always override this skill.