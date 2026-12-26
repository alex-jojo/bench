# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order attributes, evaluating conditions in sequence and applying the first true condition.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If a is false, check if the customer is a member (b) and placed the order through the app (c). If both are true, apply "Double points".
3. If neither a nor b/c is true, check if the subtotal meets the threshold (d) and includes a store-brand item (e). If both are true, apply "Free shipping".
4. If none of the above conditions are true, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h19**: "Double points" applies when the customer is a member (b) and the order includes a store-brand item (e).
- **OD-od01-h02**: "CNY 20 off" applies when the order includes a store-brand item (e) and was placed on a weekend (f).
- **OD-od01-h05**: "CNY 20 off" applies when the subtotal meets the threshold (d).

## Execution Checklist
- **Check if a (first order) is true**: If yes, apply "Double points".
- **If a is false, check if b (membership) AND c (app) are true**: If yes, apply "Double points".
- **If neither a nor b/c is true, check if d (subtotal ≥ 200) AND e (store-brand item) are true**: If yes, apply "Free shipping".
- **If none of the above, apply "No promotion"**.

## Cautions
- Conditions must be evaluated in strict order (a → b/c → d/e → f).
- Ensure each fact (a, b, c, d, e, f) is used exactly once across conditions.
- Verify that the first true condition is applied, and subsequent conditions are not evaluated.
- Environment feedback always overrides the skill's logic.