# Promotion Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on evaluated conditions in a specific order, using a default fallback when no conditions are met.

## Possible Strategies
1. Extract order facts: 
   - `a` (first order): False (prior orders = 2)
   - `b` (member): True
   - `c` (app): True
   - `d` (subtotal ≥200): False (86 < 200)
   - `e` (store-brand item): True
   - `f` (Saturday): True
2. Evaluate conditions in sequence:
   - **Condition 1**: `(a OR b)` → True (b is true) → Apply "Double points"
   - **Condition 2**: `(c OR d)` → True (c is true) → Apply "CNY 20 off"
   - **Condition 3**: `(e OR f)` → True (e and f are true) → Apply "Free shipping"
3. Select the first true condition's promotion.

## Retrieved Lessons
- **OD-od03-h04**: Rules out "Double points" if `a`, `c`, `d`, `e`, and `f` are true. However, in this case, `a` is false, so "Double points" remains valid.
- **Promotion-Evaluation-Workflow**: Conditions are evaluated in sequence, with the first true condition determining the promotion. "Double points" applies if `(a OR b)` is true.
- **OD-od03-h18**: Confirms the default "No promotion" applies only if all conditions fail. Here, condition 1 is met.

## Execution Checklist
1. **Check `a` and `b`**: Since `b` (membership) is true, condition 1 is satisfied.
2. **Apply "Double points"**: This is the first true condition, so select it immediately.
3. **Skip remaining conditions**: No need to evaluate further conditions once a true condition is found.

## Cautions
- Ensure conditions are evaluated in the specified order to avoid incorrect promotions.
- Verify that facts are correctly mapped to conditions (e.g., `a` is false, so it does not override `b`).
- The default "No promotion" is only used if all conditions are explicitly false, which is not the case here.

Current observations and environment feedback always override this skill.