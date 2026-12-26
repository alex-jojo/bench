# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion for a customer order based on structured fact combinations (a-f) with explicit condition prioritization.

## Possible Strategies
Evaluate three prioritized conditions using structured facts (a-f), applying the first matching condition or default if none match. Conditions must use all six facts exactly once across the three conditions.

## Retrieved Lessons
- **promotion-condition-evaluation-framework**: Provides hierarchical structure for evaluating promotion conditions with prioritized checks and fact usage constraints.
- **OD-od08-h12**: Demonstrates that conditions involving `e` (store-brand item) or `f` (weekend order) often trigger "Free shipping".
- **OD-od08-h06**: Shows that combinations like `d` (subtotal ≥ CNY 200) and `e` (store-brand item) trigger "Free shipping".
- **OD-od08-h07**: Indicates that `d` and `e` may trigger "CNY 20 off" if evaluated before other conditions.

## Execution Checklist
1. **Parse Order Facts**:
   - `a`: True (prior_completed_orders = 0)
   - `b`: True (membership_status = "Member")
   - `c`: False (order_channel = "Website")
   - `d`: True (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200)
   - `e`: True (product_brands = "Includes a store-brand item")
   - `f`: True (order_day = "Saturday")

2. **Evaluate Conditions in Priority Order**:
   - **Condition 1**: Check if `d AND e` (subtotal ≥ 200 AND store-brand item). If true, apply "Free shipping".
   - **Condition 2**: Check if `a AND b AND c` (first order, member, app). If true, apply "CNY 20 off".
   - **Condition 3**: Check if `f` (weekend order). If true, apply "Double points".

3. **Default Fallback**:
   - If all conditions are false, apply "No promotion".

4. **Verify Fact Usage**:
   - Ensure all six facts (a-f) are used exactly once across conditions.

## Cautions
- Must ensure each of the six facts is used exactly once across conditions.
- Order of condition evaluation is critical for correct result.
- Default case must be explicitly considered if no conditions match.
- Conflicting condition mappings (e.g., `d AND e` triggering different promotions in different instances) require prioritization based on the provided examples.

Current observations and environment feedback always override this skill.