# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts from the order metadata to select the correct promotion label.

## Possible Strategies
1. Parse the order data into the six boolean facts (a-f)
2. Evaluate the three ordered conditions sequentially using the facts
3. Select the first true condition's associated promotion or default if none apply

## Retrieved Lessons
- From OD-od12-h04: When a (first order) AND d (subtotal ≥ CNY 200) are true, the promotion "CNY 20 off" applies
- From promotion-evaluation-logic: Conditions must be evaluated in strict order, with each fact used exactly once across conditions
- From OD-od12-h01: Store-brand items (e) may relate to "Free shipping" but only if they appear in a condition after higher-priority ones

## Execution Checklist
1. Identify boolean facts from order data:
   - a: prior_completed_orders = 0 (true)
   - b: membership_status = "Member" (false)
   - c: order_channel = "App" (false)
   - d: merchandise_subtotal ≥ CNY 200 (true)
   - e: product_brands includes store-brand (true)
   - f: order_day is weekend (false)

2. Evaluate conditions in order:
   - Condition 1: a AND d → true (applies "CNY 20 off")
   - Condition 2: (b AND c) OR e → not evaluated due to Condition 1 being true
   - Condition 3: (e AND f) → not evaluated

3. Apply the first true condition's promotion ("CNY 20 off")

## Cautions
- The exact condition order is critical - different orderings could change the result
- The mapping between conditions and promotions is not fully known but inferred from patterns
- The presence of e (store-brand item) might relate to "Free shipping" but would only apply if Condition 1 were false

Current observations and environment feedback always override this skill.