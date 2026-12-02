# Determine Promotion Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the correct promotion based on order conditions, prioritizing the first true condition in the sequence: first order (a), then membership and app usage (b AND c), then subtotal and store-brand item (d AND e), and finally weekend (f). If none are true, apply "No promotion".

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If a is false, check if the customer is a member (b) and used the app (c). If true, apply "Double points".
3. If both a and (b AND c) are false, check if the subtotal meets the threshold (d) and includes a store-brand item (e). If true, apply "Free shipping".
4. If (d AND e) is false, check if the order was placed on a weekend (f). If true, apply "CNY 20 off".
5. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h05**: Applies "CNY 20 off" when subtotal meets threshold (d).
- **OD-od01-h02**: Applies "CNY 20 off" when store-brand item (e) and weekend (f).
- **OD-od01-h19**: Applies "Double points" when first order (a) or member-app (b AND c).

## Execution Checklist
- **Check a (first order)**: If true, apply "Double points".
- **Else check b AND c (membership and app usage)**: If true, apply "Double points".
- **Else check d AND e (subtotal ≥ 200 and store-brand item)**: If true, apply "Free shipping".
- **Else check f (weekend)**: If true, apply "CNY 20 off".
- **Else apply "No promotion"**.

## Cautions
- Ensure conditions are evaluated in the correct order (a → b/c → d/e → f).
- Verify that each fact is used exactly once across conditions.
- Environment feedback always overrides this skill.