# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order characteristics (first order, membership, app usage, subtotal, store-brand item, weekend placement) by evaluating conditions in sequence and applying the first true condition.

## Possible Strategies
1. Check if the order meets condition a (first order). If true, apply "Double points".
2. If a is false, check if the order meets condition b AND c (membership and app). If true, apply "Double points".
3. If neither a nor b/c is true, check if the order meets condition d AND e (subtotal ≥ 200 and store-brand item). If true, apply "CNY 20 off".
4. If none of the above, check if the order meets condition f (weekend). If true, apply "Free shipping".
5. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h07**: Applies "Double points" when a (first order) or (b AND c) (membership and app) is true.
- **OD-od01-h05**: Applies "CNY 20 off" when d (subtotal ≥ 200) AND e (store-brand item) is true.
- **evaluate-promotion-conditions**: Evaluates conditions in sequence (a → b/c → d/e → f) and applies the first true condition.

## Execution Checklist
- **Check condition a (first order)**: If true, apply "Double points".
- **Else, check condition b AND c (membership and app)**: If true, apply "Double points".
- **Else, check condition d AND e (subtotal ≥ 200 and store-brand item)**: If true, apply "CNY 20 off".
- **Else, check condition f (weekend)**: If true, apply "Free shipping".
- **Else, apply "No promotion"**.

## Cautions
- Conditions must be evaluated in the specified order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Avoid conflicting promotions from overlapping conditions.
- The order's membership status and app usage are critical for condition b and c.
- The subtotal and store-brand item are critical for condition d and e.
- Weekend placement is critical for condition f.