# Promotion Condition Evaluator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the applicable promotion (Double points, CNY 20 off, Free shipping, or No promotion) by sequentially evaluating three conditions composed of six facts (a-f) using logical operators (AND/OR).

## Possible Strategies
Evaluate three ordered conditions using all six binary facts (a-f) exactly once across conditions. Apply the first true condition's corresponding promotion. If all conditions are false, apply the default "No promotion".

## Retrieved Lessons
- **structured-promotion-evaluation**: Evaluate three ordered conditions using six facts (a-f) to determine promotions. Conditions must use all six facts without overlap.
- **structured-promotion-evaluation-pattern**: Define conditions in order, ensuring each fact is used exactly once. The first true condition determines the promotion.
- **OD-od10-h02**: When e (store-brand item) and f (weekend order) are both true, prioritize promotions tied to these factors over others.
- **OD-od10-h19**: If all conditions fail, default to "No promotion" when no facts meet promotion criteria.

## Execution Checklist
1. Map the order to the six facts:
   - a = false (prior orders exist)
   - b = true (member)
   - c = false (website, not app)
   - d = true (subtotal ≥ CNY 200)
   - e = false (third-party brands only)
   - f = false (Wednesday, not weekend)

2. Evaluate three conditions in order using all six facts exactly once. Example condition structure (based on retrieved skills):
   - Condition 1: (a AND b) → false (a is false)
   - Condition 2: (c AND d) → false (c is false)
   - Condition 3: (e AND f) → false (both e and f are false)

3. If all conditions are false, apply the default "No promotion".

## Cautions
- Ensure each of the six facts (a-f) is used exactly once across conditions.
- Conditions must be evaluated in strict order; the first true condition determines the promotion.
- Do not assume condition mappings unless explicitly stated in the task or retrieved skills.
- If the actual conditions differ from the examples, adjust the evaluation accordingly.

Current observations and environment feedback always override this skill.