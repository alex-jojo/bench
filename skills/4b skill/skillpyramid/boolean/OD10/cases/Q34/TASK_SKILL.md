# Promotion Sequential Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the store's promotion based on sequential evaluation of order conditions, ensuring all six facts are used exactly once.

## Possible Strategies
Evaluate conditions in order: first check if the customer is a first-order member (a AND b), then check if the subtotal meets threshold with store-brand items (d AND e), then check if the order was placed on weekend via app (f AND c). Apply the first true condition or default if none are met.

## Retrieved Lessons
- **OD-od10-h10**: Sequential condition evaluation with all six facts used exactly once.
- **OD-od10-h16**: Fact-based promotion mapping (subtotal ≥ 200 triggers "CNY 20 off").
- **OD-od10-h03**: Condition hierarchy framework for sequential checks.

## Execution Checklist
1. Check if `a (first order) AND b (member)` is true:
   - `a` is false (prior orders = 2)
   - `b` is true (member)
   - Condition 1: false
2. Check if `d (subtotal ≥ 200) AND e (store-brand item)` is true:
   - `d` is true (218 CNY)
   - `e` is false (third-party brands)
   - Condition 2: false
3. Check if `f (weekend) AND c (app order)` is true:
   - `f` is false (Wednesday)
   - `c` is false (Website)
   - Condition 3: false
4. Apply default "No promotion" since all conditions are false.

## Cautions
- Ensure conditions are evaluated in strict order (a AND b → d AND e → f AND c).
- Verify all six facts (a, b, c, d, e, f) are used exactly once across conditions.
- Environment feedback always overrides this skill.