# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions using the six order facts (a-f).

## Possible Strategies
Evaluate conditions sequentially based on the following structure inferred from examples:
1. **First condition**: a (first order) AND b (Member) → "Double points"
2. **Second condition**: c (app channel) AND d (subtotal ≥ CNY 200) → "CNY 20 off"
3. **Third condition**: e (store-brand item) AND f (weekend order) → "Free shipping"

If all conditions fail, default to "No promotion".

## Retrieved Lessons
- From **promotion-evaluation-logic**: Conditions must be evaluated in strict order, with the first true condition determining the promotion.
- From **OD-od12-h12**: Conditions are structured as (a AND b), (c AND d), (e AND f) mapping to "Double points", "CNY 20 off", and "Free shipping" respectively.
- From **OD-od12-h09**: When b (Member) and f (weekend) are true, "Double points" applies if it's the first condition evaluated.

## Execution Checklist
1. **Parse order facts**:
   - a = prior_completed_orders == 0 → false (2 orders exist)
   - b = membership_status == "Member" → true
   - c = order_channel == "App" → false (Website)
   - d = merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200 → false (86)
   - e = product_brands includes store-brand → true
   - f = order_day is Saturday/Sunday → true

2. **Evaluate conditions in sequence**:
   - **Condition 1**: a AND b → false AND true = **false**
   - **Condition 2**: c AND d → false AND false = **false**
   - **Condition 3**: e AND f → true AND true = **true**

3. **Map to promotion**:
   - Since **Condition 3** is true, apply **"Free shipping"**.

4. **Final check**:
   - No higher-priority conditions were true.
   - Default "No promotion" is only used if all conditions fail.

## Cautions
- Ensure conditions are evaluated in the correct sequence (a+b, c+d, e+f) as defined by the task structure.
- Do not assume overlapping facts (each of the six facts is used exactly once across conditions).
- If the observed order facts differ from the current case, re-evaluate the conditions accordingly.

Current observations and environment feedback always override this skill.