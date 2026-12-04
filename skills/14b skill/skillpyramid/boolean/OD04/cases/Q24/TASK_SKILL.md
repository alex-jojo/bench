# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign the correct promotion label based on a prioritized evaluation of three fact-based conditions and a default.

## Possible Strategies
Evaluate three conditions in sequence using the provided order facts. Each condition is a logical combination of specific facts, and the first true condition determines the promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **ordered-condition-evaluation-for-promotion-assignment**: Conditions must be checked in a predefined order, with the first true condition overriding the default. Each condition uses unique facts without overlap.
- **OD-od04-h05**: If a condition requires facts that are false (e.g., `a = false` or `b = false`), it will not trigger, even if other facts are true.
- **OD-od04-h10**: Conditions involving `b` (membership) and `f` (weekend order day) may map to promotions like "Double points" or "Free shipping" depending on the combination.

## Execution Checklist
1. **Check Condition 1**: Evaluate `a AND d` (first order + subtotal ≥ CNY 200). If true, apply **"CNY 20 off"**.
2. **Check Condition 2**: Evaluate `b AND e` (member + store-brand item). If true, apply **"Double points"**.
3. **Check Condition 3**: Evaluate `c AND f` (app + weekend order). If true, apply **"Free shipping"**.
4. **Apply Default**: If all conditions are false, apply **"No promotion"**.

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across the three conditions.
- The conditions must be evaluated in the specified order; later conditions are not checked if an earlier one is true.
- The default "No promotion" is only applied when all conditions are explicitly false.

Current observations and environment feedback always override this skill.