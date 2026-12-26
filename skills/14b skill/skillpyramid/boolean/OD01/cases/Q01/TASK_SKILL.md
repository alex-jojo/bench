# Evaluate Promotion Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate three ordered promotion conditions based on order facts (a-f) to determine the correct promotion label from four options: "Double points", "CNY 20 off", "Free shipping", or "No promotion".

## Possible Strategies
1. Evaluate conditions in strict order (Condition 1 → 2 → 3)
2. Use the first true condition to determine the promotion
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- **evaluate-ordered-promotion-conditions**: Conditions must be evaluated in sequence with unique fact combinations. The default applies only when all conditions are explicitly false.
- **OD-od01-h10**: When `a` (first order) and `b` (member) are both true, "Double points" is applied.
- **OD-od01-h13**: If `c` (app order) and `d` (subtotal ≥ CNY 200) are true, "CNY 20 off" applies.
- **OD-od01-h09**: If `e` (store-brand item) and `f` (weekend) are true, "Free shipping" may apply.

## Execution Checklist
1. **Check Condition 1**: Is `a` (first order) AND `b` (member) true?
   - If true → Apply "Double points"
2. **Check Condition 2**: Is `d` (subtotal ≥ CNY 200) AND `f` (weekend) true?
   - If true → Apply "Free shipping"
3. **Check Condition 3**: Is `c` (app order) OR `e` (store-brand item) true?
   - If true → Apply "CNY 20 off"
4. **If all conditions false**: Apply default "No promotion"

## Cautions
- Each of the six facts (a-f) must be used exactly once across the three conditions.
- Order of evaluation is critical: stop at the first true condition.
- Avoid assuming condition mappings not explicitly stated in the task definition.
- "CNY 20 off" likely requires both `d` (subtotal) and either `c` (app) or `e` (store-brand), but this is inferred from examples.

Current observations and environment feedback always override this skill.