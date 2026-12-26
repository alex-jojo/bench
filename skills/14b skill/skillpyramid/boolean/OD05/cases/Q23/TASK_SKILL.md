# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions composed of facts a-f.

## Possible Strategies
1. Parse order data into the six binary facts (a-f)
2. Evaluate conditions in strict sequence using AND/OR logic
3. Apply the first true condition's mapped promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- From **OD-od05-h08**: When order_channel = "App" (c) AND order_day = weekend (f), promotion is "CNY 20 off" (not "Double points")
- From **OD-od05-h17**: When membership_status = "Member" (b) AND merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (d), promotion is "Double points"
- From **OD-od05-h15**: When (b AND c) is true, it overrides (a AND d) for promotion selection
- From **OD-od05-h05**: When (d AND f) is true, promotion is "Free shipping"
- From **OD-od05-h14**: When (d AND e) is true, promotion may be "Free shipping"

## Execution Checklist
1. **Parse facts**:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (false)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 (false)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday/Sunday (true)

2. **Evaluate conditions in order**:
   - **Condition 1**: c AND f → false (c is false)
   - **Condition 2**: a AND b → true (both facts are true)
   - **Condition 3**: d OR e → true (e is true)

3. **Apply first true condition**:
   - Condition 2 (a AND b) is true → maps to "Double points" based on OD-od05-h17 and OD-od05-h15
   - Condition 3 (d OR e) is not evaluated as Condition 2 was true

## Cautions
- Conditions must be evaluated in strict sequence; fact reuse is strictly prohibited
- Default applies only when all conditions are false
- Environment feedback may override initial assumptions
- "Double points" mapping to (a AND b) is inferred from retrieved skills but not explicitly confirmed in this instance
- Conflicts between skill suggestions (e.g., OD-od05-h08 vs. OD-od05-h15) require prioritizing the first true condition in the evaluation sequence

Current observations and environment feedback always override this skill.