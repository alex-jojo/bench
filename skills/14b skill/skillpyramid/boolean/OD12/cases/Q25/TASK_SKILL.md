# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts from order data to select the correct promotion, prioritizing the first true condition. If all conditions are false, apply the default "No promotion".

## Possible Strategies
1. Parse order data into boolean facts (a-f)
2. Evaluate conditions in sequence using fact combinations
3. Apply the first matching condition or default

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict order, with each condition using unique fact combinations. The default "No promotion" only applies when all conditions are false.
- From **OD-od12-h04**: A condition combining a (first order) and d (subtotal ≥ 200) triggers "CNY 20 off". However, this condition is false here since a = false.
- From **OD-od12-h02**: A condition combining b (member) and c (app) triggers "CNY 20 off". This is also false here (b = false, c = false).
- From **OD-od12-h01**: A condition involving e (store-brand item) and d (subtotal ≥ 200) may trigger "Free shipping" if e is true and d is true.

## Execution Checklist
1. **Parse facts**:
   - a = false (prior_completed_orders = 2)
   - b = false (membership_status = "Regular customer")
   - c = false (order_channel = "Website")
   - d = true (merchandise_subtotal = 218 ≥ 200)
   - e = true (product_brands = "Includes a store-brand item")
   - f = false (order_day = "Wednesday")

2. **Evaluate conditions in order**:
   - **Condition 1**: Likely a AND d → false (a is false)
   - **Condition 2**: Likely b AND c → false (both false)
   - **Condition 3**: Likely e AND d → true (both true)

3. **Apply promotion**:
   - Since Condition 3 is true, apply "Free shipping"

4. **Verify**:
   - Ensure no higher-priority condition was skipped
   - Confirm that all facts are used exactly once across conditions

## Cautions
- Ensure conditions are evaluated in the exact specified order
- Verify that each fact is used in only one condition
- Default "No promotion" applies only when all conditions are false
- If Condition 3 is not e AND d, re-evaluate based on updated condition definitions

Current observations and environment feedback always override this skill.