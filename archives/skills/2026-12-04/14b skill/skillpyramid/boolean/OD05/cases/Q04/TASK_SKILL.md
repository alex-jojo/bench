# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion label (Double points, CNY 20 off, Free shipping, or No promotion) by evaluating three ordered conditions using the six order facts (a-f) in sequence, with fallback to "No promotion" if none match.

## Possible Strategies
Evaluate conditions in a predefined order (likely: 1. (a AND b) → Double points, 2. (c AND d) → CNY 20 off, 3. (e OR f) → Free shipping). Apply the first matching condition. Default to "No promotion" if all conditions fail.

## Retrieved Lessons
- promotion-evaluation-abstract-framework: Conditions must be evaluated in sequence, with the first true condition determining the promotion.
- OD-od05-h13: When (d) is true and is the first condition, "CNY 20 off" applies. However, if (a AND b) is first and true, "Double points" overrides other conditions.
- OD-od05-h09: If (a AND b) is the first condition, "Double points" applies. If (c AND d) is second, "CNY 20 off" applies. If (e OR f) is third, "Free shipping" applies.

## Execution Checklist
1. **Check if (a AND b) is true** (first order + member status). If true, apply **"Double points"**.
2. If false, **check if (c AND d) is true** (app + subtotal ≥ CNY 200). If true, apply **"CNY 20 off"**.
3. If false, **check if (e OR f) is true** (store-brand item + weekend order). If true, apply **"Free shipping"**.
4. If all conditions are false, apply the default **"No promotion"**.

## Cautions
- Ensure all six facts are used exactly once across the three conditions.
- The order of conditions is critical; changing the sequence may alter the result.
- Do not assume condition order unless explicitly documented.
- If a condition is not explicitly defined in the task, it cannot be assumed to exist.

Current observations and environment feedback always override this skill.