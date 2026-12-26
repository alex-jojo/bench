# Promotion Evaluation Checklist

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using boolean facts (a-f) to determine the applicable promotion, prioritizing the first true condition. If all conditions are false, default to "No promotion".

## Possible Strategies
1. Map order facts to boolean variables a-f
2. Evaluate conditions in strict sequence, applying the first true condition
3. Default to "No promotion" if no conditions match

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict order with unique fact combinations. The default applies only when all conditions fail.
- From **OD-od12-h04**: A condition combining a (first order) and d (subtotal ≥200) triggers "CNY 20 off", but this requires both facts to be true.
- From **OD-od12-h02**: A condition combining b (Member) and c (App) triggers "CNY 20 off", but requires both facts to be true.

## Execution Checklist
1. **Map facts to variables**:
   - a = (prior_completed_orders == 0) → false (2 orders)
   - b = (membership_status == "Member") → false ("Regular customer")
   - c = (order_channel == "App") → true
   - d = (merchandise_subtotal ≥ 200) → false (86 CNY)
   - e = (product_brands include store-brand) → false ("Third-party brands only")
   - f = (order_day is Saturday/Sunday) → false ("Wednesday")

2. **Evaluate conditions in order**:
   - **Condition 1** (e.g., a AND d): false (a and d both false)
   - **Condition 2** (e.g., b AND c): false (b is false)
   - **Condition 3** (e.g., e OR f): false (e and f both false)

3. **Select first true condition**: None of the conditions are true.

4. **Default to "No promotion"**: All conditions are false, so apply default.

## Cautions
- Ensure conditions are evaluated in the exact specified order
- Verify that fact combinations in conditions do not overlap with earlier conditions
- Confirm that the default "No promotion" is only applied when all conditions fail
- The current order's facts (a=false, b=false, d=false, e=false) rule out promotions requiring these facts

Current observations and environment feedback always override this skill.