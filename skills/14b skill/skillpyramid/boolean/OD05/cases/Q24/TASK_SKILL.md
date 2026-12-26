# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion, defaulting to "No promotion" if all conditions fail.

## Possible Strategies
1. Map order facts to the six predefined conditions (a-f)
2. Evaluate conditions in order of priority
3. Select the first true condition's associated promotion
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **promotion-condition-evaluator**: Evaluates three ordered conditions using six distinct facts (a-f) with AND/OR logic to select the first applicable promotion
- **OD-od05-h08**: Confirms that (c AND f) → "CNY 20 off" when order is placed via App on weekend
- **OD-od05-h17**: Confirms that (b AND d) → "Double points" when membership is true and subtotal ≥ 200
- **OD-od05-h05**: Confirms that (d AND f) → "Free shipping" when subtotal ≥ 200 and placed on weekend
- **OD-od05-h14**: Confirms that (d AND e) → "Free shipping" when subtotal ≥ 200 and includes store-brand item

## Execution Checklist
1. **Map facts to conditions**: 
   - a = prior_completed_orders == 0 (false in this case)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (false)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false)
   - e = product_brands contains "store-brand" (false)
   - f = order_day is Saturday/Sunday (true)

2. **Evaluate conditions in order**:
   - **Condition 1**: (c AND f) → "CNY 20 off" (false, since c is false)
   - **Condition 2**: (a AND b) → "Double points" (false, since a is false)
   - **Condition 3**: (d OR e) → "Free shipping" (false, since both d and e are false)

3. **Apply default**: If all conditions fail, apply "No promotion"

## Cautions
- Conditions must be evaluated in strict order
- Each fact (a-f) must be used exactly once across conditions
- Default promotion is only applied when all conditions are false
- Do not assume conditions unless explicitly validated by historical submissions

Current observations and environment feedback always override this skill.