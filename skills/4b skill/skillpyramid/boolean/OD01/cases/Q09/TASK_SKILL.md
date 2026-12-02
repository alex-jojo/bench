# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order characteristics (first order, membership, app usage, subtotal, store-brand item, weekend placement) by evaluating conditions in priority order.

## Possible Strategies
1. Check if the order is a first order (a). If true, apply "Double points".
2. If a is false, check if the customer is a member (b) and used the app (c). If true, apply "Double points".
3. If neither a nor (b AND c) is true, check if the subtotal meets threshold (d) and includes a store-brand item (e). If true, apply "Free shipping".
4. If none of the above, check if the order was placed on a weekend (f). If true, apply "CNY 20 off".
5. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h07**: "Double points" applies when a is true or (b AND c) is true.
- **OD-od01-h05**: "Free shipping" applies when d AND e are true.
- **OD-od01-h02**: "CNY 20 off" applies when e AND f are true.

## Execution Checklist
- **Check a (first order)**: If true, apply "Double points".
- **Else check b AND c (membership + app)**: If true, apply "Double points".
- **Else check d AND e (subtotal ≥ 200 + store-brand item)**: If true, apply "Free shipping".
- **Else check f (weekend)**: If true, apply "CNY 20 off".
- **Else apply "No promotion"**.

## Cautions
- Conditions must be evaluated in strict order (a → b/c → d/e → f).
- "No promotion" is only applied if all conditions are false.
- Prioritize the first true condition regardless of other potential matches.
- Ensure facts are evaluated as per the order's attributes (e.g., "store-brand item" is e, "weekend" is f).

Current observations and environment feedback always override this skill.