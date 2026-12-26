# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using available facts to determine the first applicable promotion, or default to "No promotion" if all conditions fail.

## Possible Strategies
1. Parse order facts into variables a-f
2. Evaluate conditions in strict sequence using fact combinations
3. Apply the first matching promotion from conditions
4. Default to "No promotion" if all conditions fail

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Conditions must be evaluated in strict order, with each fact used exactly once across conditions.
- **OD-od01-h01**: "Free shipping" requires d (subtotal ≥ CNY 200) AND e (store-brand item).
- **OD-od01-h13**: "CNY 20 off" requires c (App order) AND d (subtotal ≥ CNY 200).
- **OD-od01-h09**: "Double points" may require a (first order) AND b (Member status).

## Execution Checklist
1. **Parse Facts**: 
   - a = prior_completed_orders == 0 (true)
   - b = membership_status == "Member" (true)
   - c = order_channel == "App" (true)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping >= 200 (false: 86)
   - e = product_brands includes store-brand item (true)
   - f = order_day is Saturday/Sunday (false: Wednesday)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: If (a AND b) → Apply "Double points"
   - **Condition 2**: If (c AND d) → Apply "CNY 20 off"
   - **Condition 3**: If (e AND f) → Apply "Free shipping"

3. **Apply First True Condition**:
   - Condition 1 is true (a=0, b="Member") → Apply "Double points"

4. **Default if All Conditions Fail**:
   - If none of the conditions are true, apply "No promotion"

## Cautions
- Ensure each fact is used exactly once across conditions
- Conditions must be evaluated in strict order
- Do not assume promotion rules not explicitly defined in the task
- If environment feedback contradicts this logic, prioritize the feedback

Current observations and environment feedback always override this skill.