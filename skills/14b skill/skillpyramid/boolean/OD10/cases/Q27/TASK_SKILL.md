# Promotion Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to determine promotions, with the first true condition dictating the outcome.

## Possible Strategies
1. Parse order details into binary facts (a-f)
2. Evaluate conditions in sequence using fact combinations
3. Select first matching promotion from conditions
4. Default to "No promotion" if no conditions match

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions
- **structured-promotion-evaluation-pattern**: Abstract pattern for evaluating promotions using three ordered conditions and six binary facts
- **OD-od10-h02**: When e (store-brand item) and f (weekend order) are true, prioritize promotions tied to these factors over "Double points"
- **OD-od10-h16**: If d (subtotal ≥ CNY 200) and e (store-brand item) are true, apply "CNY 20 off"

## Execution Checklist
1. **Parse Facts**:
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (false, order via Website)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false, 86)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday/Sunday (false, Wednesday)

2. **Evaluate Conditions**:
   - Condition 1: a AND b → true (first order and member) → "Double points"
   - Condition 2: e AND f → false (store-brand item but not weekend)
   - Condition 3: c AND d → false (not app order and low subtotal)

3. **Select Promotion**:
   - First true condition (Condition 1) triggers "Double points"

## Cautions
- Conditions must be evaluated in strict sequence
- Each fact is used exactly once across conditions
- Membership status "Member" explicitly overrides "Regular customer"
- Avoid assuming conditions not explicitly defined in the task

Current observations and environment feedback always override this skill.