# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion by evaluating three ordered conditions composed of facts a-f, applying the first true condition and falling back to "No promotion" when all conditions fail.

## Possible Strategies
Evaluate conditions in order using the six distinct facts (a-f) with AND/OR logic. Each fact is used exactly once across conditions. The first true condition determines the promotion.

## Retrieved Lessons
- From OD-od05-h17: When (b AND d) is true, "Double points" applies. However, in this case, b is false (Regular customer).
- From OD-od05-h08: When (c AND f) is true, "CNY 20 off" applies. Here, f is false (Wednesday).
- From OD-od05-h14: When (d AND e) is true, "Free shipping" applies. Here, d and e are both true.

## Execution Checklist
1. **Condition 1 Check**: Evaluate (b AND d) → False (b is false)
2. **Condition 2 Check**: Evaluate (c AND f) → False (f is false)
3. **Condition 3 Check**: Evaluate (d AND e) → True (d=218 ≥ 200, e=store-brand item)
4. **Apply Promotion**: "Free shipping" from Condition 3

## Cautions
- Requires precise mapping of facts to conditions; environment feedback may reveal new condition-promotion mappings.
- Ensure each fact is used exactly once across conditions.
- Do not assume condition order or promotion mappings without explicit validation.

Current observations and environment feedback always override this skill.