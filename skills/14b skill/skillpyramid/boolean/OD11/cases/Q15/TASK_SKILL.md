# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the correct promotion label ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating order facts against three prioritized conditions, using the first matching condition or default.

## Possible Strategies
1. Parse order facts into structured variables (a-f)
2. Evaluate conditions in fixed order: 
   - Condition 1: e (store-brand item) → "CNY 20 off" 
   - Condition 2: c AND d (app + subtotal ≥200) → "Free shipping"
   - Condition 3: e AND f (store-brand + weekend) → "Double points"
3. Apply default "No promotion" if no conditions match

## Retrieved Lessons
- **OD-od11-h09**: Free shipping applies when c (app) AND d (subtotal ≥200) are true
- **OD-od11-h05**: CNY 20 off applies when e (store-brand item) is true and evaluated first
- **promotion-condition-evaluation**: Conditions must be evaluated in fixed order, with each fact used exactly once across conditions

## Execution Checklist
1. Confirm input facts:
   - e = true (Includes a store-brand item)
   - d = true (Subtotal ≥200)
   - f = true (Saturday)
   - c = false (Website, not app)
   - b = true (Member)
   - a = false (2 prior orders)

2. Evaluate conditions in order:
   - **Condition 1**: e is true → Apply "CNY 20 off"
   - **Condition 2**: c AND d = false AND true → false
   - **Condition 3**: e AND f = true AND true → true (but not evaluated as Condition 1 was true)

3. Final decision: "CNY 20 off" is applied due to Condition 1 being true

## Cautions
- Condition evaluation order is critical (e must be checked before c AND d)
- Default "No promotion" only applies if all three conditions are false
- Ensure all six facts are used exactly once across conditions

Current observations and environment feedback always override this skill.