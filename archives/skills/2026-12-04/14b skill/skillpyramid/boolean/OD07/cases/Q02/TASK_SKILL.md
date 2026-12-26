# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions composed of six unique order facts.

## Possible Strategies
1. Parse order facts into variables a-f
2. Construct three conditions using unique fact combinations
3. Evaluate conditions in sequence, applying the first true condition
4. If all conditions are false, apply the default "No promotion"

## Retrieved Lessons
- **promotion-evaluation-logic**: Conditions must be evaluated in sequence with unique fact assignments across conditions
- **OD-od07-h07**: Fact mapping for app, brand, and subtotal values when all conditions are false
- **OD-od07-h01**: Condition 3 (c AND e) maps to "CNY 20 off" when conditions 1 (d AND f) and 2 (a AND b) are false

## Execution Checklist
1. Parse order facts:
   - a = prior_completed_orders == 0 (false here)
   - b = membership_status == "Member" (false here)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal >= 200 (false here)
   - e = product_brands includes store-brand (true)
   - f = order_day is Saturday/Sunday (false here)

2. Construct conditions using unique fact assignments:
   - Condition 1: d AND f (subtotal ≥200 AND weekend) → false
   - Condition 2: a AND b (first order AND member) → false
   - Condition 3: c AND e (app AND store-brand item) → true

3. Apply first true condition:
   - Condition 3 (c AND e) maps to "CNY 20 off" based on OD-od07-h01

4. If all conditions were false, apply default "No promotion"

## Cautions
- Must ensure each of the six facts is used exactly once across conditions
- Order of condition evaluation is critical (first true condition takes precedence)
- Default is only used when all conditions are false
- Fact assignments must match the exact structure used in the current instance

Current observations and environment feedback always override this skill.