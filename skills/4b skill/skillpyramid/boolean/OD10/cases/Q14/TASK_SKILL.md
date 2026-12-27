# Promotion Sequential Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate promotions based on sequential conditions using a shared framework to ensure all six facts are used exactly once.

## Possible Strategies
1. Check if the customer is a first-order buyer (a = true) and a member (b = true) → apply "Double points".
2. If false, check if the order was placed via the app (c = true) and the subtotal is ≥ 200 CNY (d = true) → apply "CNY 20 off".
3. If false, check if the order includes a store-brand item (e = true) and was placed on Saturday/Sunday (f = true) → apply "Free shipping".
4. If all conditions are false, apply "No promotion".

## Retrieved Lessons
- **OD-od10-h08**: Sequential condition evaluation with AND logic.
- **OD-od10-h10**: Ensures all six facts are used exactly once across conditions.
- **od-od10-h13-revised**: Condition hierarchy for first-order promotions.

## Execution Checklist
- **Check a (first order) and b (member)**: Both are true → apply "Double points".
- **If false**, check **c (app) and d (subtotal ≥ 200)**: Both are true → apply "CNY 20 off".
- **If false**, check **e (store-brand) and f (weekend)**: e is true, f is false → condition false.
- **If all false**, apply "No promotion".

## Cautions
- Ensure all six facts are used exactly once across conditions.
- Verify the order day (Wednesday) is not a weekend (f = false).
- Conditions must be evaluated in the specified order. Current observations and environment feedback always override this skill.