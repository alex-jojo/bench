# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using the six predefined facts (a-f) about the order.

## Possible Strategies
1. Evaluate the first condition using its specific fact combination
2. If true, apply the associated promotion and stop evaluation
3. If false, evaluate the second condition using its fact combination
4. If true, apply the associated promotion and stop evaluation
5. If false, evaluate the third condition using its fact combination
6. If true, apply the associated promotion and stop evaluation
7. If all conditions are false, apply the default "No promotion"

## Retrieved Lessons
- **promotion-evaluation-logic**: Conditions must be evaluated in strict order with no overlap in fact combinations
- **OD-od12-h12**: Conditions are likely:
  1. a AND b → "Double points"
  2. c AND d → "CNY 20 off"
  3. e AND f → "Free shipping"
- **OD-od12-h04**: Confirms a AND d can trigger "CNY 20 off" in different contexts
- **OD-od12-h15**: Confirms c AND d triggers "Free shipping" when true
- **OD-od12-h09**: Confirms b AND f can trigger "Double points" when true

## Execution Checklist
1. Check if condition 1 (a AND b) is true:
   - a = first order (prior_completed_orders = 0)
   - b = membership status is "Member"
2. If condition 1 is false, check condition 2 (c AND d):
   - c = order placed through app
   - d = merchandise subtotal ≥ CNY 200
3. If condition 2 is false, check condition 3 (e AND f):
   - e = includes store-brand item
   - f = order placed on Saturday or Sunday
4. If all conditions are false, apply default "No promotion"

## Cautions
- Conditions must be evaluated in strict order as defined
- Each fact (a-f) is used exactly once across the three conditions
- Default "No promotion" should only be applied when all three conditions are explicitly false
- Membership status "Regular customer" makes fact b false
- Order channel "Website" makes fact c false
- Subtotal < CNY 200 makes fact d false
- Third-party brands make fact e false
- Order on Wednesday makes fact f false

Current observations and environment feedback always override this skill.