# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label (from "Double points", "CNY 20 off", "Free shipping", or "No promotion") based on the six order facts (a-f) and the task's condition evaluation rules.

## Possible Strategies
Evaluate three ordered conditions using the six facts (a-f), applying the first true condition to select a promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **check-merchandise-subtotal-for-cny20-off**: Verify subtotal threshold for promotions
- **OD-od11-h16**: Evaluate member eligibility with weekend orders and subtotal thresholds
- **OD-od11-h10**: Consider first-time member status and order channel

## Execution Checklist
1. Parse order facts into variables a-f:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (false)
   - d = merchandise_subtotal >= 200 (true)
   - e = product_brands includes "store-brand" (false)
   - f = order_day is Saturday/Sunday (true)

2. Evaluate conditions in sequence:
   - **Condition 1**: (a AND b AND c) → "Double points" (requires app placement, not met here)
   - **Condition 2**: (c AND d) → "CNY 20 off" (requires app placement, not met here)
   - **Condition 3**: (e AND f) → "Free shipping" (requires store-brand item, not met here)

3. If none of the conditions are true, apply default "No promotion"

## Cautions
- Ensure each fact is used exactly once across conditions
- Order of condition evaluation is critical (must follow the sequence in the task definition)
- Default option only applies when all conditions are false
- The order channel (c) being "Website" explicitly blocks app-based promotions

Current observations and environment feedback always override this skill.