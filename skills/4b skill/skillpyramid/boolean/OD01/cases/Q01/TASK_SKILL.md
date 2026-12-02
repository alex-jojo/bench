# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Applies the correct promotion based on order characteristics (first order, membership, app usage, subtotal, store-brand item, weekend placement) by evaluating conditions in sequence.

## Possible Strategies
1. Check if the customer is a first-order customer (a). If true, apply "Double points".
2. If a is false, check if the customer is a member (b) and used the app (c). If true, apply "Double points".
3. If a and b/c are false, check if the subtotal is ≥ CNY 200 (d) and includes a store-brand item (e). If true, apply "Free shipping".
4. If none of the above, check if the order was placed on a weekend (f). If true, apply "CNY 20 off".
5. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od01-h07**: "Double points" applies when a (first order) is true or (b AND c) is true.
- **OD-od01-h05**: "CNY 20 off" applies when d (subtotal ≥ 200) is true and e (store-brand item) is true.
- **OD-od01-h02**: "CNY 20 off" applies when e (store-brand item) and f (weekend) are true.
- **evaluate-promotion-conditions**: Sequential evaluation of conditions in order (a → b/c → d/e → f).

## Execution Checklist
- **Check condition a (first order)**: If true, apply "Double points".
- **Check condition b AND c (membership AND app usage)**: If true, apply "Double points".
- **Check condition d AND e (subtotal ≥ 200 AND store-brand item)**: If true, apply "Free shipping".
- **Check condition f (weekend)**: If true, apply "CNY 20 off".
- **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Ensure conditions are evaluated in strict order (a → b/c → d/e → f).
- Verify that each of the six facts (a, b, c, d, e, f) is used exactly once across the three conditions.
- Current observations and environment feedback always override this skill.