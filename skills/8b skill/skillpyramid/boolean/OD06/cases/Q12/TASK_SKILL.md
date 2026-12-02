# Promotion Selection by Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on ordered conditions using shared evaluation logic. This skill applies the default promotion when all conditions are false.

## Possible Strategies
Evaluate conditions in sequence using shared logic. Check if the order was placed on Saturday (f) first, then verify subtotal (d), and finally check for store-brand items (e). Map the first true condition to its corresponding promotion.

## Retrieved Lessons
- Use condition-evaluation-logic to check conditions in sequence
- Saturday orders (f) map to "Double points"
- Subtotal ≥ CNY 200 (d) also maps to "Double points"
- Store-brand items (e) map to "Free shipping"
- Default to "No promotion" if all conditions are false

## Execution Checklist
1. Check if order was placed on Saturday (f = true)
2. If Saturday condition is true, apply "Double points"
3. If Saturday condition is false, check if subtotal ≥ CNY 200 (d)
4. If subtotal condition is true, apply "Double points"
5. If all conditions are false, use default "No promotion"
6. Confirm promotion selection matches first true condition

## Cautions
- Conditions must be evaluated in the specified order (e → f → d)
- "CNY 20 off" is explicitly excluded in this instance
- Default "No promotion" only applies if all conditions fail
- Ensure correct mapping of conditions to promotions

Current observations and environment feedback always override this skill.