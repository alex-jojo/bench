# Promotion Selection Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Selects the appropriate promotion based on ordered conditions using customer/order attributes. Evaluates conditions sequentially and applies the first true condition's promotion or defaults to "No promotion".

## Possible Strategies
1. Check if the order meets the first condition (first order, membership status, or other priority criteria)
2. If not, check the second condition (subtotal threshold, store-brand items, or other secondary criteria)
3. If not, check the third condition (order day, channel, or other tertiary factors)

## Retrieved Lessons
- **od-od06-h06**: Apply "Double points" for new members (a) and existing members (b)
- **od-od06-h15**: Prioritize conditions based on order of evaluation (store-brand, Saturday, subtotal)
- **od-od06-h09**: Use condition evaluation logic for promotion selection

## Execution Checklist
1. **Check first condition**: 
   - Is this the customer's first order (a)? Yes (prior_completed_orders = 0)
   - Is the membership status "Member" (b)? Yes
   - Apply "Double points" promotion if both a and b are true
2. **If first condition fails**, check second condition:
   - Is the merchandise subtotal ≥ CNY 200 (d)? Yes (218 CNY)
   - Does the order include a store-brand item (e)? No (third-party brands only)
3. **If second condition fails**, check third condition:
   - Was the order placed on Saturday or Sunday (f)? Yes (Saturday)
4. **If all conditions fail**, apply default promotion "No promotion"

## Cautions
- Conditions must be evaluated in exact sequence
- "Double points" applies when a (first order) and b (member) are true
- "Free shipping" only applies when store-brand item (e) is first true
- Default "No promotion" only applies if all conditions fail
- Ensure each fact (a, b, c, d, e, f) is used exactly once across conditions

Current observations and environment feedback always override this skill.