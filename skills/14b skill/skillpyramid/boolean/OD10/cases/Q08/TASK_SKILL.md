# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered conditions using six binary facts (a-f) to determine promotions, with the first true condition dictating the outcome. If all conditions are false, apply the default promotion.

## Possible Strategies
1. Parse order metadata into binary facts (a-f)
2. Evaluate conditions in sequence using the mapped facts
3. Select the first applicable promotion based on condition truth values
4. Apply default promotion if no conditions are met

## Retrieved Lessons
- **structured-promotion-evaluation**: Ordered condition evaluation with six binary facts. Conditions must use all six facts without overlap, and the first true condition determines the outcome.
- **structured-promotion-evaluation-pattern**: Abstract pattern for three ordered conditions using six facts. Conditions must be logically disjoint and evaluation order determines priority.
- **OD-od10-h02**: Fact mapping for order metadata to promotion conditions. If `e` (store-brand item) and `f` (weekend order) are true, prioritize promotions tied to these factors over "Double points."
- **OD-od10-h18**: Example where conditions were `a AND b`, `c AND d`, `e AND f`. All conditions false led to "No promotion."

## Execution Checklist
1. **Parse Order Metadata**:
   - `a` (prior_completed_orders = 0) → **True**
   - `b` (membership_status = "Member") → **True**
   - `c` (order_channel = "App") → **True**
   - `d` (merchandise_subtotal_cny_before_discounts_excluding_shipping ≥ 200) → **True**
   - `e` (product_brands = "Third-party brands only") → **False**
   - `f` (order_day = "Wednesday") → **False**

2. **Evaluate Conditions in Order**:
   - **Condition 1**: `a AND b` → **True** (first order and member status)
   - **Condition 2**: `c AND d` → **True** (app order and subtotal ≥ 200)
   - **Condition 3**: `e AND f` → **False** (no store-brand item and not weekend)

3. **Select First True Condition**:
   - Since **Condition 1** is true, apply the corresponding promotion. Based on the mapping in retrieved examples, this likely maps to **"Double points"**.

4. **Apply Default if All Conditions False**:
   - Not applicable here, as Condition 1 is true.

## Cautions
- Conditions must be evaluated in the specified order.
- Each fact is used exactly once across conditions.
- Default promotion applies only when all conditions are false.
- The mapping of conditions to promotions (e.g., "Double points" for `a AND b`) is inferred from examples and may vary by store configuration.

Current observations and environment feedback always override this skill.