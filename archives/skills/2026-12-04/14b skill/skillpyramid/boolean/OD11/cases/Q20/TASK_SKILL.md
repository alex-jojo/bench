# Promotion Eligibility Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotion eligibility based on six defined facts (a-f) and three ordered conditions, selecting the first applicable promotion or defaulting to "No promotion" if all conditions fail.

## Possible Strategies
1. Parse order metadata against the six facts (a-f)
2. Evaluate conditions in strict sequence:
   - Condition 1: (a AND b) → First order + Member
   - Condition 2: (c AND d) → App + Subtotal ≥ CNY 200
   - Condition 3: (e OR f) → Store-brand item OR Weekend order
3. Select first true condition or default to "No promotion"

## Retrieved Lessons
- **check-merchandise-subtotal-for-cny20-off**: Confirms subtotal threshold validation for CNY 200
- **OD-od11-h16**: Demonstrates strict evaluation of all six facts with condition ordering
- **OD-od11-h19**: Clarifies that (a ∧ b ∧ c) triggers "Double points" but this case fails a

## Execution Checklist
1. Verify fact mapping:
   - a = prior_completed_orders == 0 → FALSE (2 orders)
   - b = membership_status == "Member" → FALSE ("Regular customer")
   - c = order_channel == "App" → TRUE
   - d = merchandise_subtotal ≥ 200 → FALSE (86 CNY)
   - e = product_brands include store-brand → FALSE ("Third-party brands only")
   - f = order_day is Saturday/Sunday → FALSE ("Wednesday")

2. Evaluate conditions in sequence:
   - Condition 1: (a AND b) → (FALSE AND FALSE) = FALSE
   - Condition 2: (c AND d) → (TRUE AND FALSE) = FALSE
   - Condition 3: (e OR f) → (FALSE OR FALSE) = FALSE

3. Apply default promotion:
   - All conditions false → "No promotion"

## Cautions
- Strictly follow condition evaluation order (1→2→3)
- Default applies only when all conditions are false
- Fact mapping must exactly match task definition
- "Double points" requires (a ∧ b ∧ c) which is not met here

Current observations and environment feedback always override this skill.