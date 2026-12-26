# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on order conditions and feedback, using the first true condition or the default.

## Possible Strategies
1. Evaluate conditions in order: 
   - Check if the order meets condition c (placed via app), d (subtotal ≥200), or e (store-brand item).
   - Use the first true condition to determine the promotion.
   - If all conditions are false, default to "No promotion".

## Retrieved Lessons
- **Condition c (app)**: When true, may trigger "Double points" if it's the first true condition.
- **Condition e (store-brand item)**: When true and evaluated before other conditions, may trigger "CNY 20 off".
- **Condition d (subtotal ≥200)**: When true and first, may trigger "Free shipping" or "CNY 20 off" depending on priority.

## Execution Checklist
- **Check condition c**: Order placed via app (true).
- **Check condition d**: Subtotal is 86 CNY (false).
- **Check condition e**: Includes store-brand item (true).
- **Map first true condition**: Since e is true and d is false, "CNY 20 off" is the correct promotion.
- **Verify feedback**: "No promotion" was incorrect, confirming "CNY 20 off" is valid.

## Cautions
- Conditions are evaluated in order; ensure correct mapping between conditions and promotions.
- Feedback invalidates "No promotion", so focus on conditions that trigger "CNY 20 off" or other applicable labels.
- Avoid assuming condition priorities not explicitly confirmed by observations.

Current observations and environment feedback always override this skill.