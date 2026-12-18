# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the correct promotion based on sequential condition evaluation using the shared condition evaluation framework.

## Possible Strategies
1. Check if the first true condition among a-f is met
2. Apply the corresponding promotion for that condition
3. If all conditions are false, default to "No promotion"

## Retrieved Lessons
- Use the shared condition evaluation logic for core condition checking
- Prioritize promotions tied to d (subtotal ≥200) when applicable
- Handle "CNY 20 off" feedback correctly by verifying condition order
- Default to "No promotion" only when all conditions are false

## Execution Checklist
- Check if the first true condition is d (subtotal ≥200):
  - If true, apply "CNY 20 off"
- Check if the first true condition is c (app) or f (Saturday):
  - If true, apply "CNY 20 off"
- Check if the first true condition is a (first order) or b (member):
  - If true, apply "Double points"
- If none of the conditions are met, default to "No promotion"

## Cautions
- Conditions must be evaluated in the order a → b → c → d → e → f
- "CNY 20 off" takes priority over other promotions when conditions are met
- Store-brand item (e) is excluded in this instance
- Default "No promotion" only applies when all conditions are false

Current observations and environment feedback always override this skill.