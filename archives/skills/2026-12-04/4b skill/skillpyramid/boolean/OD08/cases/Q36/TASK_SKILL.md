# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) based on order attributes evaluated in sequence.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Ensures conditions are evaluated in order (e → b+d → a+c) and applies "Double points" for store-brand item, member+subtotal, or first-order+app scenarios.
- **OD-od08-h19**: Overrides "Double points" for store-brand item + subtotal ≥ 200, but only if no higher-priority conditions are met.
- **OD-od08-h03**: Applies "Free shipping" only when no higher-priority promotions (like "Double points") are triggered.

## Execution Checklist
1. **Check if e (store-brand item) is true**:
   - In this case, the order includes a store-brand item → **Apply "Double points"**.
2. **If e is false**, check if b (member) and d (subtotal ≥ 200) are true:
   - Membership status is "Member", subtotal is 218 → **Apply "Double points"**.
3. **If both e and b+d are false**, check if a (first order) and c (app) are true:
   - Prior orders = 2, order channel = App → **Skip**.
4. **Default to "No promotion"** if none of the conditions are met.

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c). Prioritize the first true condition.
- "Double points" takes precedence over "Free shipping" when both conditions are met.
- "Free shipping" applies only when no higher-priority promotions (like "Double points") are triggered.
- The order day (Wednesday) and membership status are relevant for other promotions but do not override the condition hierarchy.
- Always verify that all six facts (a, b, c, d, e, f) are used across conditions.

Current observations and environment feedback always override this skill.