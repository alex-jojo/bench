# Promotion Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (from "Double points", "CNY 20 off", "Free shipping", or "No promotion") based on six predefined facts about the order.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f). The first true condition dictates the promotion. If none apply, use the default "No promotion".

## Retrieved Lessons
- **OD-od04-h02**: Confirms "CNY 20 off" applies if a (first order) AND d (subtotal ≥ CNY 200) are true.
- **OD-od04-h18**: Demonstrates that "No promotion" is the default when all conditions fail.
- **OD-od04-h10**: Shows "Double points" may apply if b (member), c (app), and e (store-brand) are true.
- **OD-od04-h14**: Suggests "Double points" may apply if d (subtotal ≥ CNY 200) AND e (store-brand) are true.
- **OD-od04-h11**: Indicates "Double points" may apply if a (first order) AND b (member) are true.

## Execution Checklist
1. Parse order attributes into the six facts:
   - a: `prior_completed_orders = 0` → false (2 orders)
   - b: `membership_status = "Member"` → false ("Regular customer")
   - c: `order_channel = "App"` → true
   - d: `subtotal ≥ CNY 200` → false (CNY 86)
   - e: `product_brands = "Includes a store-brand item"` → true
   - f: `order_day = "Saturday"` → true

2. Evaluate conditions in order:
   - **Condition 1**: a AND d → false (a is false)
   - **Condition 2**: b AND e → false (b is false)
   - **Condition 3**: c AND f → true (both facts are true)

3. Apply the first true condition:
   - If Condition 3 (c AND f) maps to "Free shipping", apply it.
   - If no condition is explicitly confirmed, default to "No promotion".

## Cautions
- Conditions must be evaluated in strict order.
- Each fact is used exactly once across conditions.
- "Regular customer" explicitly negates fact b.
- The exact mapping of conditions to promotions is not fully determined, but "Free shipping" is a plausible candidate for c AND f.
- If Condition 3 is not explicitly confirmed, default to "No promotion".

Current observations and environment feedback always override this skill.