# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition from a predefined evaluation order.

## Possible Strategies
Evaluate conditions in the order: d > e > f > a > b > c. Apply the promotion associated with the first true condition. If none are true, default to "No promotion".

## Retrieved Lessons
- **od-od02-h12**: "Free shipping" applies when weekend condition (f) is first true.
- **od-od02-h09**: "Double points" apply when app (c) and subtotal ≥ CNY 200 (d) are both true.
- **od-od02-h17**: Store-brand item (e) triggers promotion via condition evaluation.

## Execution Checklist
1. **Check condition d** (subtotal ≥ CNY 200): False (subtotal is 86).
2. **Check condition e** (store-brand item): True (product includes store-brand item).
3. **Check condition f** (weekend): True (Saturday), but e is evaluated first.
4. **Apply promotion for e**: Based on retrieved skills, "Free shipping" is associated with store-brand items (e).
5. **Default to "No promotion"**: Only if all conditions are false.

## Cautions
- Conditions must be evaluated in strict order: d > e > f > a > b > c.
- "Free shipping" is explicitly ruled out by feedback in some cases.
- Ensure all six facts are available for accurate evaluation.

Current observations and environment feedback always override this skill.