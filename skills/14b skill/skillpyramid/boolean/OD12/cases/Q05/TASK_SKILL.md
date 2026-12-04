# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six boolean facts (a-f) to determine the applicable promotion, prioritizing the first true condition. If all conditions are false, apply the default "No promotion".

## Possible Strategies
1. Parse order details into boolean facts a-f
2. Construct three conditions using the facts (each fact used once)
3. Evaluate conditions in order, applying the first true condition
4. Apply default promotion if all conditions are false

## Retrieved Lessons
- From **OD-od12-h04**: When a (first order) and d (subtotal ≥200) are true, "CNY 20 off" applies. However, in this case, a is false (prior orders = 2).
- From **OD-od12-h02**: When b (member) and c (app) are true, "CNY 20 off" applies. However, b is false (membership is "Regular customer").
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict order, with each fact used exactly once across all conditions.

## Execution Checklist
1. **Parse Facts**:
   - a = False (prior_completed_orders = 2)
   - b = False (membership_status = "Regular customer")
   - c = True (order_channel = "App")
   - d = True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - e = True (product_brands = "Includes a store-brand item")
   - f = True (order_day = "Saturday")

2. **Evaluate Conditions**:
   - **Condition 1**: a AND d → False (a is false)
   - **Condition 2**: b AND c → False (b is false)
   - **Condition 3**: e AND f → True (both are true)

3. **Apply Promotion**:
   - Based on inferred mapping from retrieved skills, Condition 3 (e AND f) likely maps to "Free shipping" (as e and f are true here).

## Cautions
- The exact mapping of conditions to promotions requires domain knowledge not explicitly provided in the task definition.
- Ensure conditions are evaluated in the correct order (Condition 1 → 2 → 3).
- If no conditions are met, default to "No promotion".

Current observations and environment feedback always override this skill.