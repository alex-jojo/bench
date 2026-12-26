# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions against the given order facts.

## Possible Strategies
Evaluate three conditions in sequence using the provided facts. Apply the first matching promotion, defaulting to "No promotion" if all conditions fail. Conditions are derived from retrieved skills and task definitions.

## Retrieved Lessons
- **promotion-evaluation-logic**: Sequential condition evaluation with fallback to "No promotion" if all conditions fail.
- **OD-od12-h15**: "Free shipping" applies if order was placed via app (c) AND subtotal ≥ CNY 200 (d).
- **OD-od12-h04**: "CNY 20 off" applies if first order (a) AND subtotal ≥ CNY 200 (d).
- **OD-od12-h12**: Three ordered conditions: 
  1. a AND b → "Double points"
  2. c AND d → "CNY 20 off"
  3. e AND f → "Free shipping"

## Execution Checklist
1. **Parse order facts**:
   - a: prior_completed_orders = 0? (false, value = 2)
   - b: membership_status = "Member"? (false, value = "Regular customer")
   - c: order_channel = "App"? (true)
   - d: merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200? (false, value = 86)
   - e: product_brands includes store-brand? (false, value = "Third-party brands only")
   - f: order_day is Saturday/Sunday? (false, value = "Wednesday")

2. **Evaluate conditions in order**:
   - **Condition 1**: a AND b → false AND false = false → Skip
   - **Condition 2**: c AND d → true AND false = false → Skip
   - **Condition 3**: e AND f → false AND false = false → Skip

3. **Apply default**: All conditions false → "No promotion"

## Cautions
- Conditions are not explicitly defined in the task input; derived from retrieved skills.
- Ensure accurate mapping of facts to conditions.
- Default case must be explicitly handled when all conditions fail.
- Environment feedback may override this logic if new conditions are revealed.

Current observations and environment feedback always override this skill.