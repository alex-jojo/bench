# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on the first true condition in a sequential evaluation of order facts.

## Possible Strategies
1. Evaluate conditions in the order: first order (a), subtotal ≥200 (d), store-brand item (e)
2. If any condition is true, apply the corresponding promotion
3. If all conditions are false, default to "No promotion"

## Retrieved Lessons
- When condition d (subtotal ≥200) is the first true condition, apply "CNY 20 off" promotion
- Prioritize promotions tied to d (subtotal ≥200) over other conditions
- Default to "No promotion" only when all conditions are false

## Execution Checklist
- Check if order is a first order (a): false (prior orders = 2)
- Check if subtotal ≥200 (d): true (218 CNY)
- Check if store-brand item (e): false (third-party brands only)
- Since d is the first true condition, apply "CNY 20 off" promotion

## Cautions
- Conditions must be evaluated in exact order
- Default applies only if all conditions fail
- Ensure subtotal calculation excludes shipping costs

Current observations and environment feedback always override this skill.