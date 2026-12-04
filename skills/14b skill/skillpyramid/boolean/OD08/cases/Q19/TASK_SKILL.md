# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for an order based on six boolean facts (a-f) and three ordered conditions, applying the first true condition or defaulting to "No promotion".

## Possible Strategies
Evaluate conditions in sequence: 
1. Check if first-order-and-app-order (a AND c) triggers "Free shipping"
2. If not, check if high-subtotal-and-store-brand (d AND e) triggers "Free shipping"
3. If not, check if weekend-and-member (b AND f) triggers "CNY 20 off"
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **od-od08-h14-logic**: Free shipping applies when d (subtotal ≥ CNY200) AND e (store-brand item) are true
- **od-od08-h15**: For first-time members (a AND b true) with weekend orders (f true), "Double points" must be excluded
- **od-od08-h17**: First-order (a=1) AND app-order (c=1) triggers "Free shipping" as the first condition

## Execution Checklist
1. Confirm a (prior_completed_orders = 0) is true
2. Confirm c (order_channel = "App") is true
3. If both a and c are true, apply "Free shipping" (per od-od08-h17)
4. If a and c are false, check d (subtotal ≥ CNY200) and e (store-brand item)
   - If both are true, apply "Free shipping" (per od-od08-h14-logic)
5. If d AND e are false, check b (membership_status = "Member") and f (order_day = weekend)
   - If both are true, apply "CNY 20 off"
6. If all conditions fail, apply "No promotion"

## Cautions
- Strictly follow the ordered condition evaluation sequence (a AND c > d AND e > b AND f)
- "Double points" is excluded when a, b, and f are true (per od-od08-h15)
- All six facts must be used exactly once across conditions
- Default to "No promotion" only when all conditions fail

Current observations and environment feedback always override this skill.