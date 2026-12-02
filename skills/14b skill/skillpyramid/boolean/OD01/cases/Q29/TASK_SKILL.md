# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three sequentially ordered conditions using the six facts (a-f) to determine the correct promotion label.

## Possible Strategies
Evaluate conditions in strict sequence. Apply the first true condition. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **sequential-promotion-evaluation**: Conditions are evaluated in sequence. The first true condition determines the promotion. Each condition must be a distinct logical combination of facts.
- **OD-od01-h16**: When a (first order) and f (weekend) are true, "CNY 20 off" applies.
- **OD-od01-h13**: When c (app) and d (subtotal ≥200) are true, "CNY 20 off" applies.
- **OD-od01-h12**: When e (store-brand item) and d (subtotal ≥200) are true, "Free shipping" applies.

## Execution Checklist
1. **Parse Order Facts**:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (false)
   - c = order_channel == "App" (false)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (true)
   - e = product_brands == "Includes a store-brand item" (true)
   - f = order_day is Saturday/Sunday (true)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: Check if a AND f are true (first order + weekend). If true, apply "CNY 20 off".
   - **Condition 2**: Check if e AND f are true (store-brand item + weekend). If true, apply "Free shipping".
   - **Condition 3**: Check if c AND d are true (app + subtotal ≥200). If true, apply "CNY 20 off".

3. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure the six facts are used exactly once across the three conditions.
- Verify the order of conditions is strictly sequential. Changing the sequence may alter the promotion outcome.
- Do not assume any condition's priority unless explicitly confirmed by the task definition.

Current observations and environment feedback always override this skill.