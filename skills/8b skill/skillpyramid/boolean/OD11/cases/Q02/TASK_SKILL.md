# Promotion Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion based on sequential condition evaluation of order attributes.

## Possible Strategies
1. Evaluate conditions in order: 
   - Check if the order is a first-time order (a)
   - Check membership status (b)
   - Check if placed via app (c)
2. Apply the first true condition's promotion
3. Default to "No promotion" if all conditions are false

## Retrieved Lessons
- When the first true condition is app (c) or subtotal ≥200 (d), apply "CNY 20 off" promotion
- Store-brand items (e) and weekend placement (f) influence promotions but are secondary conditions
- Regular customers (b false) follow default evaluation logic

## Execution Checklist
- Check if order is first-time (a): False (prior orders = 2)
- Check membership status (b): False (Regular customer)
- Check app placement (c): True
- Apply "CNY 20 off" promotion for app orders (condition c)
- Verify subtotal (86 CNY) does not affect this decision
- Confirm no conflicting conditions override this result

## Cautions
- Do not apply "CNY 20 off" if feedback indicates it's invalid
- Store-brand items (e) only influence promotions when conditions are met
- Always verify condition evaluation order matches the task specification
- Subtotal (d) and weekend (f) conditions are only evaluated if earlier conditions are false

Current observations and environment feedback always override this skill.