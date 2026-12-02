# Promotion Selection Based on Order Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion by evaluating order conditions in sequence and applying the first true condition's promotion, defaulting to "No promotion" if all conditions are false.

## Possible Strategies
Evaluate conditions in the priority order: `b` (membership status) > `c` (app placement) > `d` (subtotal ≥ CNY 200). If any of these conditions are true, apply the corresponding promotion. If all are false, default to "No promotion".

## Retrieved Lessons
- **Condition-evaluation-cny20off**: Prioritize `b`, `c`, and `d` for "CNY 20 off" eligibility.
- **OD-od12-h08**: Check `a` (first order) and `b` for "Double points".
- **OD-od12-h01**: Use shared logic for `b`, `c`, and `d` to determine promotions.

## Execution Checklist
1. **Check Membership Status (`b`)**: If true, apply "CNY 20 off".
2. **Check App Placement (`c`)**: If `b` is false but `c` is true, apply "CNY 20 off".
3. **Check Subtotal (`d`)**: If `b` and `c` are false but `d` is true, apply "CNY 20 off".
4. **Default to "No promotion"**: If all conditions (`a`, `b`, `c`) are false.

## Cautions
- Conditions `e` (store-brand) and `f` (weekend) are not evaluated here.
- Ensure conditions are checked in strict priority order: `b` > `c` > `d`.
- "Free shipping" is not evaluated unless explicitly configured in task context.

Current observations and environment feedback always override this skill.