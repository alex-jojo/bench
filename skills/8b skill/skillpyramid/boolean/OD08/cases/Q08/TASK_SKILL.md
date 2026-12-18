# Promotion Selection Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Select the correct promotion from available options based on order details and condition evaluation.

## Possible Strategies
1. Evaluate conditions in order using the six facts (a-f)
2. Use the first true condition to determine the promotion
3. If all conditions fail, apply the default "No promotion"

## Retrieved Lessons
- Conditions use unique facts from a-f (each used exactly once across three conditions)
- "Double points" was ruled out by feedback
- Subtotal ≥ CNY 200 (d) often triggers "CNY 20 off"
- App order (c) and membership (b) may influence promotions
- Saturday/Sunday (f) and store-brand (e) are other condition factors

## Execution Checklist
- Check if order was placed via app (c) and subtotal ≥ CNY 200 (d)
- Verify membership status (b) and store-brand items (e)
- Confirm order day (f) and first order status (a)
- If all conditions fail, default to "No promotion"
- Prioritize conditions in the given order

## Cautions
- Conditions may combine multiple facts (AND/OR)
- Feedback rules out specific labels but doesn't confirm others
- Ensure all six facts are uniquely applied across conditions
- Subtotal threshold (d) is critical for "CNY 20 off"

Current observations and environment feedback always override this skill.