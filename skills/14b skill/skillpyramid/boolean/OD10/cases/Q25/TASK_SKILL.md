# Promotion Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six facts (a-f) using logical operators (AND/OR).

## Possible Strategies
Evaluate three ordered conditions using all six facts (a-f) without overlap. The first true condition dictates the promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions, with the first true condition dictating the outcome.
- **structured-promotion-evaluation-pattern**: Define a high-level procedural framework for determining promotions by sequentially evaluating three conditions composed of six binary facts (a-f).

## Execution Checklist
1. **Condition 1**: Check if `d AND e` (subtotal ≥ CNY 200 AND includes store-brand item). If true, apply "CNY 20 off" (as confirmed in OD-od10-h16).
2. **Condition 2**: If Condition 1 is false, check other combinations (e.g., `e AND f` or `a AND b`). In this case, `d AND e` is true, so Condition 2 is not evaluated.
3. **Condition 3**: If Conditions 1 and 2 are false, check remaining combinations (e.g., `c AND d` or `b AND f`). Not applicable here.
4. **Default**: If all conditions are false, apply "No promotion".

## Cautions
- Conditions must be evaluated in strict order; environment feedback may override assumptions about condition mappings.
- Ensure all six facts are used exactly once across the three conditions.
- Promotions are mutually exclusive; only the first true condition applies.

Current observations and environment feedback always override this skill.