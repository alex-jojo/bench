# Promotion Assignment via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating three ordered conditions composed of specific fact combinations, with the first true condition dictating the outcome.

## Possible Strategies
Evaluate conditions in sequence: check condition 1 (a AND c AND e) → if true, apply "Double points". If false, check condition 2 (b AND d) → apply "CNY 20 off" if true. If false, check condition 3 (f) → apply "Free shipping" if true. If all conditions are false, apply default "No promotion".

## Retrieved Lessons
- From OD-od09-h03: When a (first order) and d (subtotal ≥ CNY200) are true, "CNY 20 off" applies. However, in this case, d is false, so this condition is not met.
- From OD-od09-h14: When b (Member) and d (subtotal ≥ CNY200) are true, "CNY 20 off" applies. Here, b is false, so this condition is not met.
- From OD-od09-h15: When a (first order), c (app), and e (store-brand item) are true, "Double points" applies. All three are true in this case, so this condition is met and triggers "Double points".
- From OD-od09-h18: When b (Member), c (App), and f (weekend) are true, "CNY 20 off" applies. Here, b is false, so this condition is not met.

## Execution Checklist
1. Parse order facts into a-f variables:
   - a: prior_completed_orders == 0 → True
   - b: membership_status is "Member" → False
   - c: order_channel is "App" → True
   - d: merchandise_subtotal ≥ CNY200 → False
   - e: product_brands includes store-brand → True
   - f: order_day is Saturday/Sunday → True
2. Evaluate conditions in sequence:
   - Condition 1: a AND c AND e → True → Apply "Double points"
   - If Condition 1 is false, evaluate Condition 2: b AND d → False
   - If Condition 2 is false, evaluate Condition 3: f → True → Apply "Free shipping"
   - If all conditions are false, apply "No promotion"

## Cautions
- Ensure conditions are evaluated in the correct sequence as specified.
- Verify that all six facts are used exactly once across the three conditions.
- Confirm that the default promotion is only applied when all conditions are false.
- If the order of conditions is different, the result may vary. Always follow the given evaluation order.

Current observations and environment feedback always override this skill.