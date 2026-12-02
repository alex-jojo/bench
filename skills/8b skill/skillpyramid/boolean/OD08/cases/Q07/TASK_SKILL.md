# Promotion Determination Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label based on the order's facts and the evaluated conditions.

## Possible Strategies
1. Evaluate the three ordered conditions using the order's facts.
2. Apply the first true condition to determine the promotion.
3. If all conditions are false, use the default promotion.

## Retrieved Lessons
- **Condition Prioritization**: Conditions are evaluated in order, with the first true condition determining the promotion. 
- **Key Facts**: 
  - `a` (first order) and `b` (member) may trigger "Double points".
  - `c` (app) or `d` (subtotal ≥200) may trigger "CNY 20 off".
  - `e` (store-brand) or `f` (weekend) may trigger "Free shipping".
- **Default Rule**: If all conditions are false, the default is "No promotion".

## Execution Checklist
1. **Check `a` (first order)**: True (prior completed orders = 0).
2. **Check `b` (member)**: False (membership status = "Regular customer").
3. **Check `c` (app)**: True (order channel = "App").
4. **Check `d` (subtotal ≥200)**: False (subtotal = 86 CNY).
5. **Check `e` (store-brand)**: True (product brands = "Includes a store-brand item").
6. **Check `f` (weekend)**: False (order day = "Wednesday").

- **Condition 1**: `a AND b` → False (b is false).
- **Condition 2**: `c OR d` → True (c is true). Apply "CNY 20 off".
- **Condition 3**: `e OR f` → True (e is true), but Condition 2 already triggered.

## Cautions
- Conditions must be evaluated in the specified order.
- Ensure all six facts are used across the three conditions.
- The default applies only if all conditions are false.
- Feedback confirms the correct label is determined by the first true condition.