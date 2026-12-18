# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions evaluated in sequence, using the first true condition.

## Possible Strategies
1. Evaluate conditions in the specified order.
2. Use the first true condition's associated promotion.
3. Apply the default "No promotion" if all conditions are false.

## Retrieved Lessons
- **OD-od08-h17**: "Double points" is incorrect, so focus on remaining options.
- **OD-od08-h02**: Check conditions involving the app (c) and subtotal (d), but d is false here.
- **OD-od08-h04**: Store-brand item (e) triggers a promotion, overriding the default.
- **OD-od08-h07**: Subtotal threshold (d) is relevant but false here; prioritize e or f.

## Execution Checklist
- **Check true facts**: c (app), e (store-brand), f (Saturday).
- **Evaluate conditions in order**:
  - If condition involving e (store-brand) is true, apply its promotion.
  - If condition involving f (Saturday) is true, apply its promotion.
  - If all conditions fail, use default "No promotion".
- **Select promotion**: Since e and f are true, and "Double points" is ruled out, the correct label is "Free shipping" (triggered by e or f).

## Cautions
- Assumes condition order matches task structure.
- Requires accurate mapping of facts to conditions.
- Feedback overrides all prior assumptions.

Current observations and environment feedback always override this skill.