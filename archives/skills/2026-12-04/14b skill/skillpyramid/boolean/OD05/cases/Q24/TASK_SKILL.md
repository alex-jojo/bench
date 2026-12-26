# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from a predefined hierarchy by evaluating customer order facts (a-f) in a prioritized sequence, with fallback to "No promotion" if no conditions match.

## Possible Strategies
1. Parse order metadata to determine truth values of facts a-f
2. Evaluate three ordered conditions using the facts
3. Select the first matching promotion from the condition hierarchy
4. Apply default promotion if no conditions match

## Retrieved Lessons
- **promotion-evaluation-abstract-framework**: Ordered condition evaluation with fallback to "No promotion" when all conditions fail.
- **OD-od05-h07**: Fact parsing for order metadata shows that even if one condition (d) is true, other required conditions (e.g., membership status, product brands, or order channel) must be met for a promotion to apply.
- **OD-od05-h13**: If merchandise subtotal ≥ CNY 200 (d), "CNY 20 off" is applied, but only if it is the first condition in the hierarchy.
- **OD-od05-h09**: Conditions may involve combinations like (a AND b), (c AND d), or (e OR f), with each fact used exactly once across conditions.

## Execution Checklist
1. **Parse order metadata**:
   - a: Check if `prior_completed_orders` is 0 (first order)
   - b: Confirm `membership_status` is "Member"
   - c: Verify `order_channel` is "App"
   - d: Ensure `merchandise_subtotal_cny_before_discounts_excluding_shipping` ≥ 200
   - e: Confirm `product_brands` includes "store-brand"
   - f: Check if `order_day` is Saturday or Sunday

2. **Evaluate conditions in sequence**:
   - **Condition 1**: Likely (a AND b) → "Double points" if true
   - **Condition 2**: Likely (c AND d) → "CNY 20 off" if true
   - **Condition 3**: Likely (e OR f) → "Free shipping" if true

3. **Apply the first true condition**:
   - If Condition 1 is true, apply "Double points"
   - If Condition 2 is true, apply "CNY 20 off"
   - If Condition 3 is true, apply "Free shipping"

4. **Default to "No promotion"** if all conditions are false.

## Cautions
- Conditions must be evaluated in strict sequence as defined by the store's rules.
- Fact interpretation must align with task definitions (e.g., "Member" ≠ "Regular customer").
- Default to "No promotion" only when all conditions are false.
- Do not assume condition order unless explicitly documented.

Current observations and environment feedback always override this skill.