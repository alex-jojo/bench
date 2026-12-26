# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the appropriate promotion ("Double points", "CNY 20 off", "Free shipping", or "No promotion") based on order attributes evaluated in sequence.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If both true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If both true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Evaluates store-brand item (e), member+subtotal (b+d), and first-order+app (a+c) in order. Defaults to "No promotion" if none apply.
- **OD-od08-h05**: Applies "CNY 20 off" only if "Double points" is not triggered and the order was placed via the app (c).
- **OD-od08-h07**: Applies "Free shipping" on Saturday (f) if no higher-priority promotions apply.

## Execution Checklist
1. **Check e (store-brand item)**: The order includes "Third-party brands only" → **false**.
2. **Check b (member) and d (subtotal ≥ 200)**: 
   - Membership status is "Regular customer" → **false**.
   - Subtotal is 86 CNY < 200 → **false**.
   - **Condition fails**.
3. **Check a (first order) and c (app)**: 
   - Prior completed orders = 2 → **false**.
   - Order channel = "App" → **true**.
   - **Condition fails**.
4. **Default to "No promotion"** since none of the conditions are met.

## Cautions
- Ensure each of the six facts (a, b, c, d, e, f) is used exactly once across conditions.
- Conditions must be evaluated in strict order (e → b+d → a+c).
- Environment feedback always overrides the skill's recommendations.
- "No promotion" is the default when none of the conditions are satisfied.