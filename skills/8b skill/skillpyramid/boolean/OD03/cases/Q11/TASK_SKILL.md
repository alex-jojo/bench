# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion based on evaluated conditions in a specific order. The promotion is selected by checking three conditions sequentially, with the first true condition determining the result. If none are true, the default "No promotion" applies.

## Possible Strategies
1. **Evaluate Conditions in Order**: 
   - **Condition 1**: Check if `(a OR b)` is true. If true, apply "Double points".
   - **Condition 2**: If Condition 1 is false, check if `(c OR d)` is true. If true, apply "CNY 20 off".
   - **Condition 3**: If Condition 2 is false, check if `(e OR f)` is true. If true, apply "Free shipping".
   - **Default**: If all conditions are false, apply "No promotion".

2. **Fact Utilization**: 
   - Ensure each of the six facts (`a`, `b`, `c`, `d`, `e`, `f`) is used exactly once across the three conditions.

3. **Priority of Conditions**: 
   - Prioritize conditions that involve `a` (first order) or `e` (store-brand item) as they often override other promotions.

## Retrieved Lessons
- **OD-od03-h04**: The presence of `a` (first order), `d` (subtotal ≥200), `e` (store-brand item), and `f` (Saturday) rules out "Double points" as the promotion. This suggests that conditions may prioritize `e` or `f` over `a` or `b`.
- **Promotion-Evaluation-Workflow**: Conditions are evaluated in sequence, with `(a OR b)` → "Double points", `(c OR d)` → "CNY 20 off", and `(e OR f)` → "Free shipping".
- **OD-od03-h05**: If `a` (first order) is the first true condition, the promotion is "Double points". However, feedback may rule out this option, requiring further evaluation of `e` or `f`.

## Execution Checklist
1. **Check Fact Availability**: 
   - Confirm the truth values of `a`, `b`, `c`, `d`, `e`, and `f` from the order details.
   - Example: `a = true` (prior orders = 0), `b = true` (membership = "Member"), `c = false` (order channel = "Website"), `d = true` (subtotal = 218), `e = true` (store-brand item), `f = true` (order day = "Saturday").

2. **Evaluate Conditions Sequentially**:
   - **Condition 1**: `(a OR b)` → `true` → Apply "Double points".
   - If Condition 1 is false, proceed to Condition 2.
   - If Condition 2 is false, proceed to Condition 3.
   - If all conditions are false, apply "No promotion".

3. **Verify Fact Usage**:
   - Ensure each fact is used exactly once across the three conditions.
   - Example: `a` and `b` are used in Condition 1, `c` and `d` in Condition 2, `e` and `f` in Condition 3.

## Cautions
- **Condition Overlap**: Conditions may use complex combinations (e.g., `a AND d`, `e AND f`). Ensure the logic aligns with the task's structure.
- **Feedback Conflicts**: If feedback rules out a label (e.g., "CNY 20 off"), re-evaluate earlier conditions to find an alternative.
- **Default Applicability**: "No promotion" only applies if all conditions are explicitly false, even if some facts (like `a`, `b`, `d`, `e`) are true.
- **Ambiguity in Logic**: If the correct promotion remains unresolved, recheck the conditions for potential misinterpretations or missing facts.

Current observations and environment feedback always override this skill.