# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three pre-defined conditions in order using available facts to determine the first matching promotion; default to "No promotion" if none match.

## Possible Strategies
1. Check if the first condition (order via app AND subtotal ≥ CNY 200) is met, applying "Free shipping" if true.
2. If not, check the second condition (store-brand item AND weekend order), applying "Double points" if true.
3. If not, check the third condition (member AND first order), applying "CNY 20 off" if true.
4. If all conditions fail, apply the default "No promotion".

## Retrieved Lessons
- **OD-od11-h09**: "Free shipping" applies when the order is placed via app (c) and subtotal is ≥ CNY 200 (d), regardless of other facts.
- **promotion-condition-evaluation**: Conditions must be evaluated in fixed order, with each fact used exactly once across all conditions.
- **OD-od11-h17**: "CNY 20 off" is applied only when the shared evaluation explicitly returns this label, which depends on specific fact combinations.

## Execution Checklist
1. **Verify Input Facts**:
   - `c` (order via app): TRUE (order_channel = "App")
   - `d` (subtotal ≥ CNY 200): TRUE (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218)
   - `e` (store-brand item): FALSE (product_brands = "Third-party brands only")
   - `f` (weekend order): TRUE (order_day = "Saturday")
   - `b` (member): FALSE (membership_status = "Regular customer")
   - `a` (first order): FALSE (prior_completed_orders = 2)

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `c AND d` → TRUE (app + subtotal ≥ 200). Apply "Free shipping".
   - **Condition 2**: `e AND f` → FALSE (no store-brand item).
   - **Condition 3**: `b AND a` → FALSE (not a member and not first order).

3. **Apply Result**:
   - Since Condition 1 is met, select "Free shipping" as the promotion.

## Cautions
- Ensure the condition order is strictly followed: Condition 1 (c AND d) takes precedence over all others.
- The facts must be used exactly once across conditions (no overlaps or omissions).
- If Condition 1 is false, proceed to check Condition 2, then Condition 3, and finally apply the default.

Current observations and environment feedback always override this skill.