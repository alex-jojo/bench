# Promotion Sequential Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion based on order attributes using a prioritized set of conditions.

## Possible Strategies
Evaluate three ordered conditions using six distinct facts, applying the first true condition. Default is used if all conditions are false.

## Retrieved Lessons
- **OD-od10-h08**: Sequential condition evaluator with AND logic for three conditions.
- **OD-od10-h10**: Ensures all six facts are used exactly once across conditions.
- **OD-od10-h15**: Member/order logic for first-order promotions.

## Execution Checklist
1. **Check first order and member status (a AND b)**: 
   - a = true (prior_completed_orders = 0)
   - b = true (membership_status = "Member")
   - **Condition 1 is true → Apply "Double points"**

2. **If condition 1 is false, check app and weekend (c AND f)**:
   - c = true (order_channel = "App")
   - f = true (order_day = "Saturday")
   - **Condition 2 is true → Apply "Free shipping" (if condition 1 is false)**

3. **If condition 2 is false, check subtotal and store-brand (d AND e)**:
   - d = true (merchandise_subtotal_cny_before_discounts_excluding_shipping = 218 ≥ 200)
   - e = false (product_brands = "Third-party brands only")
   - **Condition 3 is false → Proceed to default**

## Cautions
- Ensure all six facts are used exactly once across conditions.
- Prioritize condition order strictly.
- Current observations and environment feedback always override this skill.