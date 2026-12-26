# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on order conditions evaluated in sequence.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If both true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If both true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Prioritizes store-brand item (e) as the first check, then member+subtotal (b+d), then first-order+app (a+c).
- **OD-od08-h19**: Applies "Free shipping" only when both d (subtotal ≥ 200) and e (store-brand item) are true, but this is already covered by the first condition in the framework.
- **OD-od08-h07**: Prioritizes "Double points" over "Free shipping" when both conditions are met, but this is already handled by the framework's strict order.

## Execution Checklist
- **Check if e (store-brand item) is true**: Yes (order includes store-brand item).
- **If e is true**: Apply "Double points".
- **If e is false**: Check if b (member) and d (subtotal ≥ 200) are true. Here, d is true (218 CNY), but e is already true, so no further checks are needed.
- **If e and b+d are false**: Check if a (first order) and c (app) are true. Here, a is true (prior completed orders = 0), but c is false (order channel = Website), so this condition fails.
- **Default to "No promotion"**: Only if all three conditions are false.

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c).
- "Free shipping" and "CNY 20 off" are not part of the three conditions in this framework, so they are only applied if the first three conditions are false and the order day (f) is Saturday.
- The order day (Saturday) is not part of the three conditions but may trigger "Free shipping" if the first three conditions are false and the order is on Saturday. However, in this case, the first condition (e) is true, so "Free shipping" is not applicable.
- Always prioritize the first true condition from the three conditions; do not apply multiple promotions simultaneously.