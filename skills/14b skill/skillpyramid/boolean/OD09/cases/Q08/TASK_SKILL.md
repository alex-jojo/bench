# Promotion Assignment via Sequential Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional promotion selection based on six binary facts (a-f) about the order, with strict evaluation order precedence.

## Possible Strategies
Evaluate three ordered conditions composed of fact combinations, using each fact exactly once across all conditions. Apply the first true condition's corresponding promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- From **promotion-assignment-sequential-evaluation**: Structured condition evaluation requires using each fact exactly once across three conditions, with strict evaluation order.
- From **OD-od09-h14**: When `b` (Membership) and `d` (Subtotal ≥ CNY200) are both true, "CNY 20 off" is applied.
- From **OD-od09-h12**: If `b` is true and no other conditions are met, "Double points" is the fallback.
- From **OD-od09-h03**: "Free shipping" may require additional criteria like `b` being true, which is not the case here.

## Execution Checklist
1. **Parse facts**:
   - a: `true` (prior_completed_orders = 0)
   - b: `true` (membership_status = "Member")
   - c: `true` (order_channel = "App")
   - d: `true` (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200)
   - e: `false` (product_brands = "Third-party brands only")
   - f: `false` (order_day = "Wednesday")

2. **Evaluate conditions in sequence**:
   - **Condition 1**: Likely `a AND d` (first order + subtotal ≥ CNY200) → "CNY 20 off" (matches OD-od09-h14 and OD-od09-h03 patterns).
   - **Condition 2**: If Condition 1 is false, check `b AND d` (Member + subtotal ≥ CNY200) → also "CNY 20 off".
   - **Condition 3**: If Conditions 1 and 2 are false, check `e OR f` (store-brand item or weekend order) → false here.

3. **Apply result**:
   - Since Condition 1 (`a AND d`) is true, apply "CNY 20 off".

## Cautions
- Ensure each fact is used exactly once across conditions.
- Evaluation order strictly determines the outcome.
- Do not assume conditions based on untested fact groupings.
- Default "No promotion" applies only if all three conditions are false.

Current observations and environment feedback always override this skill.