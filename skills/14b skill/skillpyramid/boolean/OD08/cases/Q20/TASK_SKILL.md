# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility for an order based on six distinct boolean facts and three ordered conditions, applying the first true condition or default if none apply.

## Possible Strategies
1. Map order attributes to boolean facts a-f
2. Evaluate three ordered conditions using the facts
3. Apply the first true condition or default promotion

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when merchandise subtotal ≥ CNY200 (d) AND order includes store-brand item (e)
- **OD-od08-h15**: Weekend orders (f) and membership status (b) have specific constraints
- **evaluate-conditions-and-apply-promotion**: Core logic for evaluating ordered conditions with unique fact usage

## Execution Checklist
1. Parse order details into boolean facts:
   - a = (prior_completed_orders == 0) → false
   - b = (membership_status == "Member") → false
   - c = (order_channel == "App") → true
   - d = (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200) → false
   - e = (product_brands contains "store-brand") → false
   - f = (order_day is Saturday or Sunday) → false

2. Evaluate three ordered conditions using the facts:
   - Condition 1: (d AND e) → "Free shipping" (not met)
   - Condition 2: (a AND c) → "Free shipping" (not met)
   - Condition 3: (b AND d) → "Double points" (not met)

3. Apply default promotion "No promotion" since all conditions are false

## Cautions
- Ensure condition evaluation order is strictly followed
- Verify that all six facts are uniquely used across conditions
- Handle membership status correctly ("Regular customer" = non-member)

Current observations and environment feedback always override this skill.