# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate order conditions to determine the applicable promotion. The three priority conditions are checked in order: store-brand item (e), member+subtotal (b+d), and first-order+app (a+c). The first true condition determines the promotion, or "No promotion" if none are met.

## Possible Strategies
1. Check if the order includes a store-brand item (e). If true, apply "Double points".
2. Else, check if the customer is a member (b) and the subtotal is ≥ CNY 200 (d). If both are true, apply "Double points".
3. Else, check if the order is the first (a) and placed via the app (c). If both are true, apply "Double points".
4. Else, apply "No promotion".

## Retrieved Lessons
- **apply-double-points-based-on-conditions**: Prioritize store-brand item (e) as the first condition for "Double points".
- **OD-od08-h19**: Apply "Free shipping" only when both d (subtotal ≥ 200) and e (store-brand item) are true, but this case does not meet d.
- **OD-od08-h05**: "CNY 20 off" applies only if "Double points" is not triggered and the order was placed via the app (c), which is false here.

## Execution Checklist
1. **Check e (store-brand item)**: The order includes a store-brand item → **true**.
2. **Apply "Double points"** since e is true. No need to check subsequent conditions.

## Cautions
- Conditions must be evaluated in strict order (e → b+d → a+c).
- "Free shipping" requires both d and e to be true, which is not the case here.
- "CNY 20 off" is not applicable because the order was placed via Website (not the app) and "Double points" already applies.
- Always prioritize the first true condition in the sequence.

Current observations and environment feedback always override this skill.