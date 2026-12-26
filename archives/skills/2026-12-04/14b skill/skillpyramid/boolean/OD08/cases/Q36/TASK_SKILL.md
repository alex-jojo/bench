# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which promotion applies based on six boolean facts (a-f) and three ordered conditions, using the first true condition or default if all fail.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), applying the first true condition to select from four promotion options. Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping when merchandise subtotal ≥ CNY 200 (d) and includes store-brand item (e)
- **evaluate-conditions-and-apply-promotion**: Core logic for evaluating ordered conditions and applying promotions
- **OD-od08-h15**: Evaluate conditions with constraints on weekend orders and membership status

## Execution Checklist
1. Identify which of the six facts apply to the current order:
   - a: Is this the customer's first order? (prior_completed_orders == 0)
   - b: Is membership status "Member"? (membership_status == "Member")
   - c: Was the order placed through the app? (order_channel == "App")
   - d: Is merchandise subtotal ≥ CNY 200? (merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200)
   - e: Does the order include a store-brand item? (product_brands == "Includes a store-brand item")
   - f: Was the order placed on Saturday or Sunday? (order_day in ["Saturday", "Sunday"])

2. Define three ordered conditions using the six facts, ensuring each fact is used exactly once across all conditions. Example condition order based on retrieved skills:
   - Condition 1: (d AND e) → "Free shipping" (from od-od08-h14-logic)
   - Condition 2: (b AND c) → "Double points" (from OD-od08-h17)
   - Condition 3: (a OR f) → "CNY 20 off" (from OD-od08-h15)

3. Evaluate conditions in order:
   - If Condition 1 is true (d AND e), apply "Free shipping"
   - Else if Condition 2 is true (b AND c), apply "Double points"
   - Else if Condition 3 is true (a OR f), apply "CNY 20 off"
   - Else apply default "No promotion"

## Cautions
- Condition evaluation order is critical and must be inferred from skill patterns
- Default promotion is only applied when all three conditions are false
- Must ensure each of the six facts is used exactly once across the three conditions

Current observations and environment feedback always override this skill.